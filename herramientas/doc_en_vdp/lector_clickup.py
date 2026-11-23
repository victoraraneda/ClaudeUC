"""Lector de la tarea de ClickUp para la documentación en Unity Catalog (P-32). Sin dependencias de Databricks: se puede probar localmente.

Qué hace
- `parsear_spec(markdown, miembros)`: convierte el `markdown_description` de una tarea "Producto base" (plantilla actual del DDC) en la spec
  {"ficha": {...}, "columnas": {col: {...}}, "hash": "..."}.
- `leer_tarea(task_id, token)`: llama a la API de ClickUp (solo lectura) y devuelve (markdown, estado_de_la_tarea, miembros).

Reglas de seguridad / fidelidad (hallazgos de la auditoría 2026-11-23)
- **Lista blanca**: solo se extraen los campos nombrados abajo; el resto del texto de la tarea se descarta. Nunca se imprime ni se guarda el contenido crudo.
- **Sin inventar**: un campo ausente queda vacío (se avisa en el validador del bloque); NO hay fallback que copie la clasificación de la tabla a las columnas.
- Los vocabularios se normalizan a snake_case (publico, interno, normal, personal...).
- `responsable_tecnico` se resuelve a un correo con la lista de miembros del workspace: nombre exacto o, si no, coincidencia única; ambigüedad o ausencia = vacío (aviso).
- `detalle_fuentes` se compone de forma determinista desde las tablas "Fuentes de datos (inputs)" de la tarea: "<sistema> (capa <capa>): <tabla>, <tabla>".
"""
import hashlib, json, re, unicodedata

API = "https://api.clickup.com/api/v2"


def _norm(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    return " ".join("".join(c for c in s if unicodedata.category(c) != "Mn").casefold().split())


def _snake(s):
    return _norm(s).replace(" ", "_") if str(s or "").strip() else ""


def _limpia(t):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t or "")           # enlaces markdown [texto](url) -> texto
    t = re.sub(r"\\([_*#\[\]()<>|!`.\-+])", r"\1", t)             # escapes de markdown (\_ \# ...)
    t = re.sub(r"<br\s*/?>", " ", t, flags=re.I)
    t = re.sub(r"\*\*|__", "", t)
    return " ".join(t.split())


def _tablas(md):
    """Devuelve una lista de (titulo_previo, encabezados, filas) para cada tabla markdown del texto."""
    lineas = md.split("\n")
    out, i = [], 0
    while i < len(lineas):
        if lineas[i].lstrip().startswith("|") and i + 1 < len(lineas) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lineas[i + 1]):
            previo = ""
            for j in range(i - 1, -1, -1):
                if lineas[j].strip():
                    previo = lineas[j].strip()
                    break
            cab = [_limpia(c) for c in lineas[i].strip().strip("|").split("|")]
            filas, k = [], i + 2
            while k < len(lineas) and lineas[k].lstrip().startswith("|"):
                celdas = re.split(r"(?<!\\)\|", lineas[k].strip().strip("|"))
                filas.append([_limpia(c) for c in celdas])
                k += 1
            out.append((_limpia(previo), cab, filas))
            i = k
        else:
            i += 1
    return out


def _correo(nombre, miembros):
    """miembros: {nombre_completo: correo}. Nombre exacto; si no, coincidencia única por contención de todas las palabras."""
    directo = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", nombre or "")
    if directo:                      # la tarea ya trae el correo (texto o enlace mailto)
        return directo.group(0)
    n = _norm(nombre)
    if not n:
        return ""
    exactos = [c for m, c in miembros.items() if _norm(m) == n]
    if len(exactos) == 1:
        return exactos[0]
    palabras = n.split()
    parecidos = [c for m, c in miembros.items() if all(p in _norm(m).split() for p in palabras)]
    return parecidos[0] if len(set(parecidos)) == 1 else ""


def parsear_spec(markdown, miembros=None, task_url=""):
    md = markdown or ""
    miembros = miembros or {}
    tablas = _tablas(md)
    atrib = {}
    for previo, cab, filas in tablas:
        if len(cab) >= 2 and _norm(cab[0]) == "atributo":
            for f in filas:
                if len(f) >= 2:
                    atrib[_norm(f[0])] = f[1]
    ficha = {
        "descripcion": atrib.get("descripcion del producto", ""),
        "objetivo": atrib.get("objetivo del producto", ""),
        "granularidad": "",
        "detalle_fuentes": "",
        "dominio": _snake(atrib.get("dominio de datos", "")),
        "subdominio": _snake(atrib.get("subdominio", "")),
        "data_owner": atrib.get("data owner", ""),
        "data_steward_producto": atrib.get("data steward del producto", ""),
        "data_steward_origen": atrib.get("data steward de origen", ""),
        "responsable_tecnico": _correo(atrib.get("responsable tecnico", ""), miembros),
        "clasificacion_producto": _snake(atrib.get("clasificacion del producto", "")),
        "origen_descripcion": "especificacion",
        "tarea_origen": task_url,
    }
    # Granularidad: texto tras "¿Qué representa una fila en esta tabla?" hasta "¿Qué SÍ entra..."
    mm = re.search(r"qu[eé] representa una fila en esta tabla\??", md, re.I)
    if mm:
        resto = md[mm.end():]
        corte = re.search(r"¿?\s*qu[eé] s[ií] entra|¿?\s*qu[eé] no entra|llaves e identificadores", resto, re.I)
        ficha["granularidad"] = _limpia(resto[: corte.start() if corte else len(resto)]).strip(" :")
    # Fuentes: tablas "Tablas" de la sección de inputs (columnas: nombre fuente, sistema de origen, capa de ingesta)
    grupos = {}
    for previo, cab, filas in tablas:
        h = [_norm(c) for c in cab]
        if "nombre fuente" in h and ("sistema de origen" in h or "tipo de origen" in h) and _norm(previo) == "tablas":
            i_n, i_s = h.index("nombre fuente"), h.index("sistema de origen" if "sistema de origen" in h else "tipo de origen")
            i_c = h.index("capa de ingesta") if "capa de ingesta" in h else None
            for f in filas:
                if len(f) > max(i_n, i_s):
                    nombre, sistema = f[i_n], f[i_s]
                    m_cs = re.search(r"\(([a-z_]+\.[a-z_0-9]+)\)", sistema)
                    if m_cs and "." not in nombre:   # formato "Tipo de origen" = "Tabla (silver_dev.esquema)" y Nombre fuente = tabla
                        nombre, sistema = f"{m_cs.group(1)}.{nombre}", ""
                    clave = (sistema, f[i_c] if i_c is not None and len(f) > i_c else "")
                    grupos.setdefault(clave, []).append(nombre)
    ficha["detalle_fuentes"] = "; ".join((f"{s} (capa {c})" if s and c else (s or (f"capa {c}" if c else "Fuentes"))) + ": " + ", ".join(ts) for (s, c), ts in grupos.items())
    # Columnas: tabla "Campos requeridos" (Campo | Tipo | Descripción | Regla | Clasificación de sensibilidad | Tag...)
    columnas = {}
    for previo, cab, filas in tablas:
        h = [_norm(c) for c in cab]
        es_clasif = lambda x: "sensibilidad" in x or x == "clasificacion del dato"   # plantillas: "Clasificación de sensibilidad" o "Clasificación del dato"
        if h and h[0] == "campo" and any(es_clasif(x) for x in h) and "descripcion" in h:
            i_d = h.index("descripcion")
            i_s = next(i for i, x in enumerate(h) if es_clasif(x))
            for f in filas:
                if len(f) > max(i_d, i_s) and f[0]:
                    columnas[f[0]] = {"descripcion": f[i_d], "sensibilidad_dato": _snake(f[i_s]), "origen_descripcion": "especificacion"}
    spec = {"ficha": ficha, "columnas": columnas}
    spec["hash"] = hash_spec(spec)
    return spec


def hash_spec(spec):
    return hashlib.sha256(json.dumps({"ficha": spec["ficha"], "columnas": spec["columnas"]}, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]


def leer_tarea(task_id, token, timeout=20):
    """Solo lectura. Devuelve (markdown_description, estado, miembros{nombre: correo}). Lanza excepción si falla (el bloque la captura)."""
    import urllib.request
    def get(url):
        req = urllib.request.Request(url, headers={"Authorization": token})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    t = get(f"{API}/task/{task_id}?include_markdown_description=true")
    miembros = {}
    try:
        for team in get(f"{API}/team").get("teams", []):
            for m in team.get("members", []):
                u = m.get("user", {})
                if u.get("username") and u.get("email"):
                    miembros[u["username"]] = u["email"]
    except Exception:
        pass   # sin lista de miembros el correo queda vacío y el validador lo avisa
    return t.get("markdown_description") or t.get("description") or "", (t.get("status") or {}).get("status", ""), miembros

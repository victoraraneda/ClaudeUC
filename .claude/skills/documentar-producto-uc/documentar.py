"""Genera el SQL de documentación de Unity Catalog (COMMENT y tags) desde los dos CSV del manual UC v0.2.

NO ejecuta nada que escriba: solo SELECT sobre information_schema y escribe un archivo .sql para revisión.

Uso:
  python -I documentar.py --productos productos.csv --columnas columnas.csv [--catalogo gold_dev]
                          [--salida documentacion_<fecha>.sql] [--sin-catalogo]

CSV (encabezados exactos, UTF-8):
  productos.csv: esquema, objeto, descripcion, objetivo, granularidad, detalle_fuentes, dominio, subdominio, data_owner,
                 data_steward_producto, data_steward_origen, responsable_tecnico, clasificacion_producto,
                 origen_descripcion, fecha_validacion_descripcion, tarea_origen
  columnas.csv:  esquema, objeto, columna, descripcion, sensibilidad_dato, origen_descripcion

Validaciones (manual §5 y Anexo E):
  - Forma: campos obligatorios, vocabularios controlados, granularidad no nula.
  - responsable_tecnico debe ser un correo (no un nombre). subdominio: aún no definido, por ahora su ausencia es solo ADVERTENCIA (será obligatorio al definirse).
    Estándar: snake_case en TODOS los tags de vocabulario controlado (clasificacion_producto, sensibilidad_dato,
    origen_descripcion, dominio, subdominio): si el CSV trae 'Público' o 'Generada por IA' se convierte a snake_case y
    se avisa (publico, generada_por_ia). No aplica a correos, URL, fechas ni a nombres de personas/áreas (data_owner,
    data_steward_*). Para subdominio: (minúsculas, sin tildes, separado por _), si no, ERROR con el valor sugerido. Vocabulario ABIERTO
    que crece (vocab_subdominio.txt): un valor nuevo da ADVERTENCIA y una variante de uno existente da ERROR, para no
    fragmentar el indicador del plan estratégico.
  - Contra el objeto real: columna declarada que no existe = ERROR; columna sin declarar = ADVERTENCIA.
  - Condición de escritura (Anexo C): solo emite sentencias para atributos vacíos o distintos del catálogo.
Salida: reporte por pantalla (cobertura, brechas, advertencias) y el archivo .sql (si no hay errores).
"""
import argparse, csv, datetime, json, os, pathlib, re, subprocess, sys, tempfile, time, unicodedata

DB = r"C:\databricks_cli\databricks.exe"
WH = "df8d6251c0eb71da"
ENV = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1")

VOCAB = {
    # Estándar (2026-11-17): los valores de tags de vocabulario controlado van en snake_case (minúsculas, sin tildes).
    "clasificacion_producto": {"publico", "interno", "confidencial"},
    "sensibilidad_dato": {"normal", "personal", "sensible"},
    "origen_descripcion": {"especificacion", "generada_por_ia", "curada_manualmente"},
}
OBLIG_PROD = ["esquema", "objeto", "descripcion", "objetivo", "granularidad", "dominio", "data_owner",
              "data_steward_producto", "data_steward_origen", "responsable_tecnico", "clasificacion_producto",
              "origen_descripcion", "tarea_origen"]
OBLIG_COL = ["esquema", "objeto", "columna", "descripcion", "sensibilidad_dato", "origen_descripcion"]
TAGS_PROD = ["dominio", "subdominio", "data_owner", "data_steward_producto", "data_steward_origen", "responsable_tecnico",
             "clasificacion_producto", "origen_descripcion", "fecha_validacion_descripcion", "tarea_origen"]
TAGS_COL = ["sensibilidad_dato", "origen_descripcion"]


def api(method, path, body=None):
    args = [DB, "api", method, path, "-p", "DEFAULT"]
    if body is not None:
        tmp = pathlib.Path(tempfile.gettempdir()) / f"doc_uc_{os.getpid()}.json"
        tmp.write_text(json.dumps(body), encoding="utf-8")
        args += ["--json", f"@{tmp}"]
    r = subprocess.run(args, capture_output=True, text=True, env=ENV, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("ERROR CLI: " + r.stderr[:500])
    return json.loads(r.stdout)


def select(statement):
    d = api("post", "/api/2.0/sql/statements", {"warehouse_id": WH, "statement": statement,
                                                  "wait_timeout": "50s", "format": "JSON_ARRAY"})
    while d["status"]["state"] in ("PENDING", "RUNNING"):
        time.sleep(3)
        d = api("get", f"/api/2.0/sql/statements/{d['statement_id']}")
    if d["status"]["state"] != "SUCCEEDED":
        raise SystemExit("FALLÓ SQL: " + json.dumps(d["status"])[:500])
    return d.get("result", {}).get("data_array", [])


EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
VOCAB_SUBDOMINIO = pathlib.Path(__file__).with_name("vocab_subdominio.txt")


SNAKE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")


def _norm(s):  # clave de comparación: sin tildes, minúsculas, '_' y espacios equivalentes
    s = unicodedata.normalize("NFD", str(s).replace("_", " "))
    return " ".join("".join(c for c in s if unicodedata.category(c) != "Mn").casefold().split())


def a_snake(s):
    return _norm(s).replace(" ", "_")


def subdominios_conocidos():
    if not VOCAB_SUBDOMINIO.exists():
        return []
    return [l.strip() for l in VOCAB_SUBDOMINIO.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def q(s):  # literal SQL entre comillas simples
    return "'" + str(s).replace("\\", "\\\\").replace("'", "''") + "'"


ALIAS = {"steward_producto": "data_steward_producto", "steward_origen": "data_steward_origen"}
LEGACY_TAGS = ["steward_producto", "steward_origen"]  # nombres del manual v0.2, reemplazados (P-17)


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    for fila in filas:  # acepta CSV con los nombres antiguos del manual
        for viejo, nuevo in ALIAS.items():
            if viejo in fila and nuevo not in fila:
                fila[nuevo] = fila.pop(viejo)
    return filas


def compone_comment(p):
    """Anexo B: descripcion + Objetivo + Granularidad + Fuentes, en orden fijo."""
    partes = [p["descripcion"].strip(), f"Objetivo: {p['objetivo'].strip()}",
              f"Granularidad: {p['granularidad'].strip()}"]
    if p.get("detalle_fuentes", "").strip():
        partes.append(f"Fuentes: {p['detalle_fuentes'].strip()}")
    return "\n".join(partes)


SNAKE_CAMPOS_PROD = ["dominio", "clasificacion_producto", "origen_descripcion"]   # subdominio se valida aparte (estricto)
SNAKE_CAMPOS_COL = ["sensibilidad_dato", "origen_descripcion"]
convertidos = []


def a_snake_tags(filas, campos, etiqueta):
    """Los CSV del Coordinador pueden traer 'Público' o 'Generada por IA': se convierten a snake_case y se avisa."""
    for f in filas:
        for c in campos:
            v = f.get(c, "")
            if v.strip() and not SNAKE.match(v):
                n = a_snake(v)
                convertidos.append((etiqueta, c, v, n))
                f[c] = n
    return filas


MULTI = "multiples_fuentes"   # valor reservado de data_steward_origen (antes 'Múltiples fuentes'), en snake_case desde 2026-11-17


def a_multi(filas):
    for f in filas:
        v = f.get("data_steward_origen", "")
        if v.strip() and v != MULTI and _norm(v) == _norm(MULTI):
            convertidos.append(("productos", "data_steward_origen", v, MULTI)); f["data_steward_origen"] = MULTI
    return filas


def vigente(filas, clave):
    """Anexo A: si el CSV trae varias versiones, vale la última (por fecha_registro si existe, si no por orden)."""
    out = {}
    for f in filas:
        out[tuple(f[k] for k in clave)] = f
    return out


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--productos", required=True)
    ap.add_argument("--columnas", required=True)
    ap.add_argument("--catalogo", default="gold_dev")
    ap.add_argument("--salida", default="")
    a = ap.parse_args()
    if a.catalogo.endswith("_prod"):
        raise SystemExit("Este script no se usa sobre catálogos _prod (la aplicación en prod la hace el service principal).")

    prods = vigente(a_multi(a_snake_tags(leer(a.productos), SNAKE_CAMPOS_PROD, "productos")), ["esquema", "objeto"])
    cols = vigente(a_snake_tags(leer(a.columnas), SNAKE_CAMPOS_COL, "columnas"), ["esquema", "objeto", "columna"])
    avisos_conv = sorted({f"{e} {c}: valores convertidos a snake_case (ej.: '{v}' -> '{n}')" for e, c, v, n in convertidos})
    errores, avisos, sentencias = [], [], []
    avisos.extend(avisos_conv)

    # --- Forma ---
    for k, p in prods.items():
        for c in OBLIG_PROD:
            if not p.get(c, "").strip():
                errores.append(f"productos {k}: falta '{c}'")
        for t, v in VOCAB.items():
            if t in p and p[t].strip() and p[t] not in v:
                errores.append(f"productos {k}: {t}='{p[t]}' fuera del vocabulario {sorted(v)}")
        rt = p.get("responsable_tecnico", "").strip()
        if rt and not EMAIL.match(rt):
            errores.append(f"productos {k}: responsable_tecnico debe ser un correo (algo@dominio), no '{rt}'")
        sd = p.get("subdominio", "")
        if not sd.strip():
            avisos.append(f"productos {k}: falta 'subdominio' (aún no definido; será obligatorio cuando se defina); no se emite el tag")
        else:
            conocidos = subdominios_conocidos()
            if not SNAKE.match(sd):
                errores.append(f"productos {k}: subdominio='{sd}' debe estar en snake_case (minúsculas, sin tildes, palabras separadas por _); sugerido: '{a_snake(sd)}'")
            elif sd not in conocidos:
                parecido = [c for c in conocidos if _norm(c) == _norm(sd)]
                if parecido:
                    errores.append(f"productos {k}: subdominio='{sd}' es una variante de '{parecido[0]}' (usar exactamente ese valor)")
                else:
                    avisos.append(f"productos {k}: subdominio nuevo '{sd}' (no está en vocab_subdominio.txt); agregarlo si se aprueba")
        if p.get("data_steward_origen") == MULTI and not p.get("detalle_fuentes", "").strip():
            errores.append(f"productos {k}: data_steward_origen='multiples_fuentes' exige detalle_fuentes")
    for k, c in cols.items():
        for campo in OBLIG_COL:
            if not c.get(campo, "").strip():
                errores.append(f"columnas {k}: falta '{campo}'")
        for t in ("sensibilidad_dato", "origen_descripcion"):
            if c.get(t, "").strip() and c[t] not in VOCAB[t]:
                errores.append(f"columnas {k}: {t}='{c[t]}' fuera del vocabulario {sorted(VOCAB[t])}")
    for (esq, obj, col) in cols:
        if (esq, obj) not in prods:
            errores.append(f"columnas ({esq}.{obj}.{col}): el objeto no tiene ficha en productos.csv")

    # --- Contra el objeto real y condición de escritura ---
    resumen = []
    for (esq, obj), p in prods.items():
        fq = f"{a.catalogo}.{esq}.{obj}"
        info = select(f"SELECT comment FROM {a.catalogo}.information_schema.tables "
                      f"WHERE table_schema={q(esq)} AND table_name={q(obj)}")
        if not info:
            avisos.append(f"{fq}: el objeto aún no existe; se valida solo la forma y no se emite SQL para él")
            continue
        com_actual = info[0][0] or ""
        reales = {r[0]: (r[1] or "") for r in select(
            f"SELECT column_name, comment FROM {a.catalogo}.information_schema.columns "
            f"WHERE table_schema={q(esq)} AND table_name={q(obj)}")}
        declaradas = {c for (e, o, c) in cols if (e, o) == (esq, obj)}
        for c in sorted(declaradas - set(reales)):
            errores.append(f"{fq}: columna declarada '{c}' no existe en el objeto")
        sin_declarar = sorted(set(reales) - declaradas)
        for c in sin_declarar:
            avisos.append(f"{fq}: columna del objeto sin definición registrada: '{c}'")
        # tabla
        nuevo = compone_comment(p)
        n_prod = 0
        if com_actual.strip() != nuevo.strip():
            sentencias.append(f"COMMENT ON TABLE {fq} IS {q(nuevo)};"); n_prod += 1
        tags_act = {r[0]: r[1] for r in select(
            f"SELECT tag_name, tag_value FROM {a.catalogo}.information_schema.table_tags "
            f"WHERE schema_name={q(esq)} AND table_name={q(obj)}")}
        cols_tags_act = {}
        for r in select(f"SELECT column_name, tag_name, tag_value FROM {a.catalogo}.information_schema.column_tags "
                        f"WHERE schema_name={q(esq)} AND table_name={q(obj)}"):
            cols_tags_act.setdefault(r[0], {})[r[1]] = r[2]
        viejos = [t for t in LEGACY_TAGS if t in tags_act]
        if viejos:
            sentencias.append(f"ALTER TABLE {fq} UNSET TAGS ({', '.join(q(t) for t in viejos)});")
        tags = ", ".join(f"{q(t)} = {q(p[t])}" for t in TAGS_PROD
                         if p.get(t, "").strip() and tags_act.get(t) != p[t])
        if tags:
            sentencias.append(f"ALTER TABLE {fq} SET TAGS ({tags});")
        # columnas
        n_col = 0
        for c in sorted(declaradas & set(reales)):
            d = cols[(esq, obj, c)]
            if reales[c].strip() != d["descripcion"].strip():
                sentencias.append(f"COMMENT ON COLUMN {fq}.{c} IS {q(d['descripcion'].strip())};"); n_col += 1
            ct = ", ".join(f"{q(t)} = {q(d[t])}" for t in TAGS_COL
                           if d.get(t, "").strip() and cols_tags_act.get(c, {}).get(t) != d[t])
            if ct:
                sentencias.append(f"ALTER TABLE {fq} ALTER COLUMN {c} SET TAGS ({ct});")
        cobertura = 100.0 * len(declaradas & set(reales)) / max(1, len(reales))
        resumen.append((fq, len(reales), len(declaradas & set(reales)), cobertura, n_prod, n_col))

    # --- Reporte ---
    print("== Reporte de documentación (solo lectura)")
    for fq, n, d, cov, np_, nc in resumen:
        print(f"{fq}: {d}/{n} columnas con definición ({cov:.0f} %); COMMENT de tabla a escribir: {np_}; "
              f"COMMENT de columnas a escribir: {nc}")
    for e in errores:
        print("ERROR:", e)
    for v in avisos:
        print("ADVERTENCIA:", v)
    if errores:
        print("\nNo se genera SQL mientras haya errores.")
        sys.exit(1)
    salida = a.salida or f"documentacion_{datetime.date.today():%Y%m%d}.sql"
    cab = (f"-- Generado {datetime.datetime.now():%Y-%m-%d %H:%M} desde {a.productos} y {a.columnas}\n"
           f"-- Catálogo de destino: {a.catalogo}. REVISAR antes de ejecutar. Los tags requieren APPLY TAG.\n")
    pathlib.Path(salida).write_text(cab + "\n".join(sentencias) + "\n", encoding="utf-8")
    print(f"\nSQL escrito en {salida} ({len(sentencias)} sentencias). No se ejecutó nada.")


if __name__ == "__main__":
    main()

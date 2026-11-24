"""Agrega el bloque de documentación (bloque_doc.py) al nodo python final de un VDP (P-32). NO escribe en Databricks.

Uso:
  python -I agregar_bloque.py --vdp <entrada.ipynb> --salida <salida.ipynb> --spec <spec.json> --task-id <id ClickUp>
         [--tabla gold_dev.esquema.tabla_prueba] [--avisos gold_dev.esquema.tabla_avisos]

- Busca el nodo python que contiene la marca '# ---------------- Salida del nodo' (patrón del equipo: nodo "fechas_gold"/"creacion_tabla")
  y la marca '# ---------------- Entrada' (necesaria para el modo solo-documentar).
- Inserta en la cabecera YAML y en el código generado (indentado como el resto del nodo):
  1) las DEFINICIONES del bloque + la guardia del modo solo-documentar, justo antes de la marca de Entrada (antes de leer/transformar datos);
  2) la LLAMADA a la documentación, justo antes de la marca de Salida (después de la carga).
- Modo solo-documentar (H6 del consejo 2026-11-23): con el parámetro de ejecución `doc_solo=true` el nodo NO carga datos; documenta la tabla
  que ya existe y termina. Los nodos anteriores del VDP son perezosos y no se ejecutan mientras este nodo no haga una acción sobre ellos.
- Agrega `DOC_ACTIVA = True` junto a `DRY_RUN`. Con --tabla cambia la tabla destino (para pruebas).
- El spec.json lo genera `generar_spec.py`.
"""
import argparse, json, pathlib, re, sys

MARCA = "# ---------------- Salida del nodo ----------------"
ENTRADA = "# ---------------- Entrada ----------------"
LLAMADA = "# ---------------- Llamada a la documentacion ----------------"
SOLO = '''# ---------------- Modo solo-documentar (H6) ----------------
DOC_SOLO = False
try:
    DOC_SOLO = str(dbutils.widgets.getAll().get("doc_solo", "false")).strip().lower() in ("true", "1", "yes", "on")
except Exception:
    DOC_SOLO = False
if DOC_SOLO and DOC_ACTIVA and (not DRY_RUN) and (not bool(config.get("is_preview", False))):
    if not spark.catalog.tableExists(table):
        raise ValueError(f"doc_solo: la tabla {table} no existe; primero hay que cargarla")
    _doc_ejecutar(table)
    print("[doc] modo solo-documentar: no se cargaron datos ni se tocaron las filas de la tabla")
    return {"result": spark.table(table)}
'''


def T(c):
    return "".join(c["source"]) if isinstance(c["source"], list) else c["source"]


def indentar(texto, n=4):
    return "\n".join((" " * n + l) if l.strip() else "" for l in texto.split("\n"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vdp", required=True); ap.add_argument("--salida", required=True); ap.add_argument("--spec", required=True)
    ap.add_argument("--task-id", required=True); ap.add_argument("--tabla", default=""); ap.add_argument("--avisos", default="")
    ap.add_argument("--secret-scope", default="clickup"); ap.add_argument("--secret-key", default="token")
    a = ap.parse_args()
    d = json.load(open(a.vdp, encoding="utf-8"))
    spec = pathlib.Path(a.spec).read_text(encoding="utf-8")
    json.loads(spec)
    assert "'''" not in spec, "el spec no puede contener triple comilla simple"
    lector = pathlib.Path(__file__).with_name("lector_clickup.py").read_text(encoding="utf-8")
    lector = lector[lector.index("import hashlib"):]   # sin la docstring del módulo
    lector = lector.replace('"""', "'''")   # el código va dentro de un bloque """...""" de la cabecera YAML del nodo: no puede contener triples comillas dobles
    bloque = (pathlib.Path(__file__).with_name("bloque_doc.py").read_text(encoding="utf-8")
              .replace("{{SECRET_SCOPE}}", a.secret_scope).replace("{{SECRET_KEY}}", a.secret_key).replace("{{LECTOR}}", lector)
              .replace("{{TASK_ID}}", a.task_id).replace("{{SPEC_JSON}}", spec)
              .replace("{{AVISOS_TABLA}}", a.avisos or "gold_dev.gobernanza.documentacion_avisos_v2"))
    assert '"""' not in bloque and '"""' not in SOLO, "el bloque no puede contener triples comillas dobles (rompen la cabecera del nodo)"
    assert bloque.count(LLAMADA) == 1, "bloque_doc.py debe tener exactamente una marca de llamada"
    defs, llamada = bloque.split(LLAMADA)
    llamada = LLAMADA + llamada
    n = 0
    for c in d["cells"]:
        s = T(c)
        if "template: python" in s[:400] and MARCA in s:
            if "Documentacion en Unity Catalog (P-32)" in s:
                raise SystemExit("El nodo ya tiene el bloque de documentación")
            if ENTRADA not in s:
                raise SystemExit("El nodo no tiene la marca de Entrada: patrón no soportado para el modo solo-documentar")
            # YAML y código generado: misma sangría de 4 espacios; replace() cambia las dos copias
            s = s.replace(MARCA, indentar(llamada).lstrip(" ") + "\n" + " " * 4 + MARCA)
            s = s.replace(ENTRADA, indentar(defs + "\n" + SOLO).lstrip(" ") + "\n" + " " * 4 + ENTRADA)
            s = re.sub(r"(\n\s+DRY_RUN = False[^\n]*\n)", lambda m: m.group(1) + "    DOC_ACTIVA = True   # documentar en Unity Catalog tras la carga (P-32)\n", s)
            if a.tabla:
                s = re.sub(r'table = "[^"]+"', f'table = "{a.tabla}"', s)
            c["source"] = s.splitlines(True)
            n += 1
    if n == 0:
        raise SystemExit("No se encontró un nodo python con la marca de salida")
    pathlib.Path(a.salida).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Bloque agregado en {n} celda(s). Salida: {a.salida}")


if __name__ == "__main__":
    main()

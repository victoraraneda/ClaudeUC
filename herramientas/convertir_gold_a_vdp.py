"""Convierte notebooks 'Gold: pcd.*' (framework YAML/Scala, una etapa SQL) a VDP (Lakeflow Designer, *.designer.ipynb).

Cada notebook origen tiene: `val sql = \"\"\"...\"\"\"`, `val tableName = "gold_dev.<esquema>.<tabla>"` y `val writeMode`.
El VDP resultante tiene: un nodo `source` por cada tabla leída (nombre del nodo = nombre de la tabla, el SQL las referencia por
ese nombre), un nodo `sql` y un nodo `output` (overwrite a la misma tabla). Cambio pedido: `last_updated` ->
`fecha_actualizacion_silver` (solo la palabra completa; los alias como `max_last_updated` no se tocan).

Uso:
  python -I convertir_gold_a_vdp.py --origen <carpeta .py exportados> --plantilla <VDP simple .ipynb> --salida <carpeta>
        [--solo dim_sexo,dim_region]

La plantilla es la exportación JUPYTER de un VDP simple (3 tipos de celda: source, sql, output). NO escribe en Databricks.
Los hashes (`previewCodeHash`, `codegenHash`, `description.hash`) se copian/derivan de la plantilla: verificar al abrir en el Designer.
"""
import argparse, hashlib, json, pathlib, re, sys, time, uuid

LAST = re.compile(r"\blast_updated\b")
TABLA = re.compile(r"\b((?:silver|gold|bronze)_(?:dev|prod))\.([a-z_0-9]+)\.([a-z_0-9]+)\b")


def leer_origen(ruta):
    t = pathlib.Path(ruta).read_text(encoding="utf-8")
    t = chr(10).join(re.sub(r"^# MAGIC ?", "", l) for l in t.split(chr(10)))   # quita el prefijo de las celdas %scala del formato fuente
    sqls = re.findall(r'val sql: String = """(.*?)"""', t, re.S)
    tn = re.findall(r'val tableName: String = "([^"]+)"', t)
    wm = re.findall(r'val writeMode: String = "([^"]+)"', t)
    desc = re.findall(r'var stageDescription: String = "([^"]*)"', t)
    assert len(sqls) == 1 and len(tn) == 1 and wm == ["overwrite"], (ruta, len(sqls), tn, wm)
    return {"sql": re.sub(r";\s*$", "", sqls[0].strip()), "tabla": tn[0], "descripcion": desc[0] if desc else ""}


def fuentes(sql):
    """Tablas realmente leídas: se ignoran las menciones dentro de comentarios (`-- ...` y `/* ... */`)."""
    sin_coment = re.sub(r"/\*.*?\*/", "", re.sub(r"--[^\n]*", "", sql), flags=re.S)
    vistos, orden = set(), []
    for m in TABLA.finditer(sin_coment):
        k = ".".join(m.groups())
        if k not in vistos:
            vistos.add(k); orden.append(k)
    return orden


CTE = re.compile(r"(?:\bWITH|,)\s*([A-Za-z_][A-Za-z_0-9]*)\s+AS\s*\(", re.I)


def nombres_nodo(sql, srcs):
    """Nombre del nodo = nombre de la tabla; si el SQL define un CTE con ese mismo nombre (que taparía a la fuente),
    se usa `<esquema>_<tabla>` para evitar el choque."""
    ctes = {m.group(1).lower() for m in CTE.finditer(sql)}
    nombres = {}
    for s in srcs:
        _, esq, tab = s.split(".")
        nombres[s] = f"{esq}_{tab}" if tab.lower() in ctes else tab
    return nombres


def sql_para_vdp(sql, srcs):
    """Referencias cualificadas -> nombre del nodo; last_updated -> fecha_actualizacion_silver."""
    nom = nombres_nodo(sql, srcs)
    for s in srcs:
        sql = re.sub(r"\b" + re.escape(s) + r"\b", nom[s], sql)
    return LAST.sub("fecha_actualizacion_silver", sql)


def h8(txt):
    return hashlib.md5(txt.encode("utf-8")).hexdigest()[:8]


def T(c):
    return "".join(c["source"]) if isinstance(c["source"], list) else c["source"]


def cabecera(campos, extra_config, entradas):
    """YAML de la cabecera de un nodo, en el mismo orden que el Designer."""
    l = ['"""', f"id: {campos['id']}", f"template: {campos['template']}", f"templateVersion: {campos['ver']}",
         f"name: {campos['name']}", "position:", f"  x: {campos['x']}", f"  y: {campos['y']}", "description:",
         f"  text: {campos['desc']}", f"  hash: {h8(campos['desc'])}", f"previewCodeHash: {campos['pch']}",
         f"codegenHash: {campos['cgh']}", f"updatedAt: {int(time.time() * 1000)}", "config:"] + extra_config + \
        ["checkpoint:", "  mode: auto"]
    if entradas:
        l.append("input:")
        for n, pto in entradas:
            l += [f"  - node: {n}", "    input_port: data", f"    output_port: {pto}"]
    else:
        l.append("input: []")
    l.append('"""')
    return "\n".join(l)


def cuerpo(celda):
    return celda.split('# generated from the system', 1)[1]


def valores_plantilla(celda):
    g = lambda k: re.search(rf"^{k}: (\S+)$", celda, re.M).group(1)
    return g("previewCodeHash"), g("codegenHash"), g("templateVersion")


def nueva_celda(plantilla_meta, texto):
    meta = json.loads(json.dumps(plantilla_meta))
    meta["application/vnd.databricks.v1+cell"]["nuid"] = str(uuid.uuid4())
    return {"cell_type": "code", "execution_count": 0, "metadata": meta, "outputs": [], "source": texto.splitlines(True)}


def construir(origen, plant, nombre):
    celdas = [T(c) for c in plant["cells"]]
    c_src = next(c for c in celdas if "template: source" in c.split("\n", 8)[2] or "template: source" in c[:200])
    c_sql = next(c for c in celdas if "template: sql" in c[:200])
    c_out = next(c for c in celdas if "template: output" in c[:200])
    meta_cel = plant["cells"][0]["metadata"]
    srcs = fuentes(origen["sql"])
    nom = nombres_nodo(origen["sql"], srcs)
    n = len(srcs)
    sql_id, out_id = f"sql_{n}", f"output_{n + 1}"
    cat, esq, tab = origen["tabla"].split(".")
    nuevas = []
    # --- sources ---
    pch, cgh, ver = valores_plantilla(c_src)
    y0 = 115.0
    for i, s in enumerate(srcs):
        cab = cabecera({"id": f"source_{i}", "template": "source", "ver": ver, "name": nom[s], "x": 143.8, "y": round(y0 + 152.5 * i, 1),
                        "desc": "Read data from a specified table in the data lake.", "pch": pch, "cgh": cgh},
                       ["  table_source:", f"    tableName: {s}"], [])
        cod = cuerpo(c_src)
        cod = cod.replace("source_0", f"source_{i}")
        cod = re.sub(r'"tableName": "[^"]+"', f'"tableName": "{s}"', cod, count=1)
        nuevas.append(cab + "\n\n# generated from the system" + cod)
    # --- sql ---
    pch, cgh, ver = valores_plantilla(c_sql)
    q = sql_para_vdp(origen["sql"], srcs).replace("\r\n", "\n").replace("\n", "\r\n")
    ymid = round(y0 + 152.5 * max(0, n - 1) / 2, 1)
    entradas = [(f"source_{i}", "data") for i in range(n)]
    cab = cabecera({"id": sql_id, "template": "sql", "ver": ver, "name": f'"Gold: {esq}.{tab}"', "x": 438.0, "y": ymid,
                    "desc": (origen["descripcion"] or f"Build {tab}"), "pch": pch, "cgh": cgh},
                   ["  query: " + json.dumps(q, ensure_ascii=False)], entradas)
    cod = cuerpo(c_sql)
    cod = re.sub(r'config = \{\n    "query": .*?\n\}\n', lambda m: 'config = {\n    "query": ' + json.dumps(q, ensure_ascii=False) + '\n}\n', cod, count=1, flags=re.S)
    if n:
        data = ",\n".join(f'        ctx["source_{i}.data"]' for i in range(n))
        srcl = ",\n".join('        {\n            "node": "source_%d",\n            "output_port": "data",\n            "name": "%s",\n            "df_name": "%s"\n        }' % (i, nom[s], nom[s]) for i, s in enumerate(srcs))
        bloque = 'inputs = {\n    "data": [\n' + data + '\n    ],\n    "data__sources": [\n' + srcl + '\n    ]\n}\n'
    else:
        bloque = 'inputs = {\n    "data": [],\n    "data__sources": []\n}\n'
    cod = re.sub(r'inputs = \{\n    "data": \[.*?\n    \]\n\}\n', lambda m: bloque, cod, count=1, flags=re.S)
    cod = cod.replace("sql_2", sql_id)
    nuevas.append(cab + "\n\n# generated from the system" + cod)
    # --- output ---
    pch, cgh, ver = valores_plantilla(c_out)
    cab = cabecera({"id": out_id, "template": "output", "ver": ver, "name": origen["tabla"], "x": 703.2, "y": ymid,
                    "desc": f"Create or replace a table in {cat}.{esq} named {tab} by overwriting with the input data.", "pch": pch, "cgh": cgh},
                   ["  output_type: table", f"  catalog: {cat}", f"  schema: {esq}", f"  table_name: {tab}", "  write_mode: overwrite"],
                   [(sql_id, "result")])
    cod = cuerpo(c_out)
    cod = cod.replace("gold_dev.estudiante.periodos_academicos", origen["tabla"])
    cod = cod.replace('"schema": "estudiante"', f'"schema": "{esq}"').replace('"table_name": "periodos_academicos"', f'"table_name": "{tab}"')
    cod = cod.replace("sql_2", sql_id).replace("output_3", out_id)
    nuevas.append(cab + "\n\n# generated from the system" + cod)
    meta = json.loads(json.dumps(plant["metadata"]))
    meta["application/vnd.databricks.v1+notebook"]["notebookName"] = nombre
    return {"cells": [nueva_celda(meta_cel, t) for t in nuevas], "metadata": meta, "nbformat": 4, "nbformat_minor": 0}, srcs, q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--origen", required=True); ap.add_argument("--plantilla", required=True); ap.add_argument("--salida", required=True)
    ap.add_argument("--solo", default="")
    a = ap.parse_args()
    plant = json.load(open(a.plantilla, encoding="utf-8"))
    out = pathlib.Path(a.salida); out.mkdir(parents=True, exist_ok=True)
    solo = set(x for x in a.solo.split(",") if x)
    resumen = []
    for f in sorted(pathlib.Path(a.origen).glob("*.py")):
        o = leer_origen(f)
        tab = o["tabla"].split(".")[-1]
        ajuste = ""
        if "silver_prod." in o["sql"]:   # decisión del usuario (2026-11-19): los VDP de dev leen silver_dev
            o["sql"] = o["sql"].replace("silver_prod.", "silver_dev.")
            ajuste = "lecturas de silver_prod cambiadas a silver_dev"
        if tab == "fact_decreto":   # decisión del usuario (2026-11-19): mantener STRING como en gold_prod (con ANSI salían BIGINT)
            s0 = o["sql"]
            s1 = re.sub(r"CASE\s+WHEN codigo_estado = 4", "CAST(CASE\n        WHEN codigo_estado = 4", s0, count=1)
            s1 = s1.replace("END AS id_estado_solicitud_decreto", "END AS STRING) AS id_estado_solicitud_decreto", 1)
            s1 = s1.replace("COALESCE(codigo_tipo_decreto,-1) AS id_tipo_decreto", "CAST(COALESCE(codigo_tipo_decreto,-1) AS STRING) AS id_tipo_decreto", 1)
            assert s1.count("AS STRING) AS id_") == 2, "no se aplicó el CAST a los dos ids"
            o["sql"] = s1
            ajuste = (ajuste + "; " if ajuste else "") + "id_estado_solicitud_decreto e id_tipo_decreto con CAST(... AS STRING) (tipo de gold_prod)"
        if tab == "dim_estado_solicitud_decreto":   # el origen termina con una línea suelta que no es SQL ("F,H,I,F-inactiva, ...")
            nuevo = re.sub(r"\n[ \t]*F,H,I,F-inactiva[^\n]*\s*$", "", o["sql"])
            if nuevo != o["sql"]:
                o["sql"] = nuevo; ajuste = "se quitó la línea final 'F,H,I,F-inactiva, H-inactiva,I-inactiva' (texto suelto, SQL inválido en el origen)"
        if solo and tab not in solo and f.stem.split('pcd.', 1)[1] not in solo:
            continue
        nombre = f"pcd.{f.stem.split('pcd.', 1)[1]} - VDP.designer.ipynb"   # nombre según el notebook origen
        nb, srcs, q = construir(o, plant, nombre)
        (out / nombre).write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
        resumen.append({"tabla": o["tabla"], "archivo": nombre, "fuentes": srcs, "nodos": nombres_nodo(o["sql"], srcs), "last_updated_reemplazados": len(LAST.findall(o["sql"])), "ajuste": ajuste, "sql": q})
    (out / "_resumen.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(resumen)} VDP generados en {out}")


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    main()

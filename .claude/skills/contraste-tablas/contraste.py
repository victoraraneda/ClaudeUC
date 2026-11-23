"""Contraste de dos tablas de Databricks por clave completa (solo conteos, nunca filas).

Uso:
  python -I contraste.py <tabla_nueva> <tabla_legado> [--excluir col1,col2] [--por periodo_academico]
                         [--mapear nuevo=legado,nuevo2=legado2]

Ejemplo:
  python -I contraste.py gold_dev.estudiante.secciones gold_prod.estudiantes.secciones --por periodo_academico

Qué hace:
  1. Lee las columnas de ambas tablas en information_schema (solo metadatos).
  2. Usa las columnas comunes (sin distinguir mayúsculas), menos las excluidas y las de auditoría de carga.
     Con --mapear se pueden emparejar columnas con otro nombre (p. ej. rut_estudiante=rut).
  3. Castea todo a texto para tolerar cambios de tipo (INT/LONG/STRING/DOUBLE).
  4. Imprime filas y filas distintas de cada lado, y cuántas filas hay solo en un lado (EXCEPT en ambos sentidos).
  5. Con --por <columna> reparte por esa columna las filas que faltan y las que sobran (top 12).

Requiere el CLI nuevo de Databricks y el perfil DEFAULT. Solo ejecuta SELECT.
"""
import json, os, subprocess, sys, tempfile, time, pathlib, argparse

DB = r"C:\databricks_cli\databricks.exe"
WH = "df8d6251c0eb71da"  # gobd_mdi_analyst_sql_compute (verificar que esté RUNNING)
AUDITORIA = {"fecha_ultima_ejecucion", "ultima_ejecucion", "fecha_creacion", "fecha_actualizacion",
             "fecha_creacion_origen", "fecha_actualizacion_origen", "huella_registro"}
ENV = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1")


def api(method, path, body=None):
    args = [DB, "api", method, path, "-p", "DEFAULT"]
    tmp = None
    if body is not None:
        tmp = pathlib.Path(tempfile.gettempdir()) / f"contraste_{os.getpid()}.json"
        tmp.write_text(json.dumps(body), encoding="utf-8")
        args += ["--json", f"@{tmp}"]
    r = subprocess.run(args, capture_output=True, text=True, env=ENV, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("ERROR CLI: " + r.stderr[:600])
    return json.loads(r.stdout)


def sql(statement):
    d = api("post", "/api/2.0/sql/statements", {"warehouse_id": WH, "statement": statement,
                                                  "wait_timeout": "50s", "format": "JSON_ARRAY"})
    while d["status"]["state"] in ("PENDING", "RUNNING"):
        time.sleep(3)
        d = api("get", f"/api/2.0/sql/statements/{d['statement_id']}")
    if d["status"]["state"] != "SUCCEEDED":
        raise SystemExit("FALLÓ SQL: " + json.dumps(d["status"])[:600])
    cols = [c["name"] for c in d["manifest"]["schema"]["columns"]]
    return cols, d.get("result", {}).get("data_array", [])


def columnas(tabla):
    cat, sch, tab = tabla.split(".")
    _, rows = sql(f"SELECT column_name FROM {cat}.information_schema.columns "
                  f"WHERE table_schema='{sch}' AND table_name='{tab}' ORDER BY ordinal_position")
    if not rows:
        raise SystemExit(f"No existe o no se puede leer: {tabla}")
    return [r[0] for r in rows]


def mostrar(titulo, res):
    cols, rows = res
    print(f"== {titulo}")
    print(" | ".join(cols))
    for r in rows:
        print(" | ".join("" if v is None else str(v) for v in r))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nueva"); ap.add_argument("legado")
    ap.add_argument("--excluir", default="")
    ap.add_argument("--por", default="")
    ap.add_argument("--mapear", default="", help="nuevo=legado,... para columnas con otro nombre")
    a = ap.parse_args()

    cn, cl = columnas(a.nueva), columnas(a.legado)
    mapa = dict(p.split("=") for p in a.mapear.split(",") if p)  # nuevo -> legado
    excl = {e.strip().lower() for e in a.excluir.split(",") if e} | AUDITORIA
    ln = {c.lower(): c for c in cl}
    pares = []  # (col_nueva, col_legado)
    for c in cn:
        if c.lower() in excl:
            continue
        objetivo = mapa.get(c, c).lower()
        if objetivo in ln and ln[objetivo].lower() not in excl:
            pares.append((c, ln[objetivo]))
    solo_n = [c for c in cn if c.lower() not in {p[0].lower() for p in pares} and c.lower() not in excl]
    usadas_l = {p[1].lower() for p in pares}
    solo_l = [c for c in cl if c.lower() not in usadas_l and c.lower() not in excl]
    print(f"Columnas comparadas ({len(pares)}): {', '.join(p[0] for p in pares)}")
    print(f"Solo en nueva: {solo_n or '-'}\nSolo en legado: {solo_l or '-'}\n")

    sel_a = ", ".join(f"CAST({n} AS STRING) AS c{i}" for i, (n, _) in enumerate(pares))
    sel_b = ", ".join(f"CAST({l} AS STRING) AS c{i}" for i, (_, l) in enumerate(pares))
    base = (f"WITH a AS (SELECT {sel_a} FROM {a.nueva}), b AS (SELECT {sel_b} FROM {a.legado}), "
            f"ad AS (SELECT DISTINCT * FROM a), bd AS (SELECT DISTINCT * FROM b)")
    mostrar("Conteos", sql(base + """ SELECT (SELECT count(*) FROM a) filas_nueva, (SELECT count(*) FROM ad) distintas_nueva,
        (SELECT count(*) FROM b) filas_legado, (SELECT count(*) FROM bd) distintas_legado,
        (SELECT count(*) FROM (SELECT * FROM bd EXCEPT SELECT * FROM ad)) solo_legado,
        (SELECT count(*) FROM (SELECT * FROM ad EXCEPT SELECT * FROM bd)) solo_nueva"""))
    if a.por:
        idx = next((i for i, (n, _) in enumerate(pares) if n.lower() == a.por.lower()), None)
        if idx is None:
            print(f"(--por {a.por}: no es una columna comparada)"); return
        for titulo, op in (("Faltan en la nueva, por " + a.por, "bd EXCEPT SELECT * FROM ad"),
                           ("Sobran en la nueva, por " + a.por, "ad EXCEPT SELECT * FROM bd")):
            mostrar(titulo, sql(base + f" SELECT c{idx} AS {a.por}, count(*) filas FROM "
                                       f"(SELECT * FROM {op}) GROUP BY 1 ORDER BY 2 DESC LIMIT 12"))


if __name__ == "__main__":
    main()

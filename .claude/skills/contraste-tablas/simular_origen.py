"""Simula un VDP con otro origen de datos (p. ej. silver_dev -> silver_prod) SIN ESCRIBIR NADA y cuenta los NULL.

Toma el nodo SQL del VDP desde su exportación en `contexto/<carpeta>/<VDP>.yaml.md`, lo ejecuta como un SELECT (con las
fuentes como CTE) con el origen actual y con el origen cambiado, y compara los resultados por clave completa.

Uso:
  python -I simular_origen.py <yaml.md> --reemplazar silver_dev=silver_prod
         [--actual gold_dev.estudiante.programas_academicos] [--referencia gold_prod.estudiantes.programas_academicos]
         [--nulos carrera,id_carrera] [--audit fecha_ultima_ejecucion]

Salida (solo conteos, nunca filas):
  1. NULL por columna en la variante con el origen actual y en la variante con el origen nuevo.
  2. Fidelidad: variante actual vs la tabla `--actual` (debe dar 0 y 0 si la tabla está fresca).
  3. Diferencias: variante nueva vs variante actual, y vs la tabla `--referencia` (p. ej. el legado de prod).
  4. Textos vacíos y con espacios en los bordes en las columnas de `--nulos`.

Limitaciones: soporta VDP con nodos `source` -> `sql` (en cadena) -> `output`. Los nodos de otro tipo (join, filter, etc.)
no se simulan. El reemplazo se aplica como texto en nombres de tablas y en el SQL. Requiere `pyyaml`, el CLI nuevo de
Databricks y el warehouse del CLAUDE.md. Leer un catálogo `_prod` distinto de `gold_prod` requiere OK del usuario.
"""
import argparse, json, os, pathlib, re, subprocess, sys, tempfile, time
import yaml

DB = r"C:\databricks_cli\databricks.exe"
WH = "df8d6251c0eb71da"
ENV = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1")


def api(method, path, body=None):
    args = [DB, "api", method, path, "-p", "DEFAULT"]
    if body is not None:
        tmp = pathlib.Path(tempfile.gettempdir()) / f"sim_{os.getpid()}.json"
        tmp.write_text(json.dumps(body), encoding="utf-8")
        args += ["--json", f"@{tmp}"]
    r = subprocess.run(args, capture_output=True, text=True, env=ENV, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("ERROR CLI: " + r.stderr[:500])
    return json.loads(r.stdout)


def sql(statement):
    d = api("post", "/api/2.0/sql/statements", {"warehouse_id": WH, "statement": statement, "wait_timeout": "50s", "format": "JSON_ARRAY"})
    while d["status"]["state"] in ("PENDING", "RUNNING"):
        time.sleep(3)
        d = api("get", f"/api/2.0/sql/statements/{d['statement_id']}")
    if d["status"]["state"] != "SUCCEEDED":
        raise SystemExit("FALLÓ SQL: " + json.dumps(d["status"])[:700])
    return [c["name"] for c in d["manifest"]["schema"]["columns"]], d.get("result", {}).get("data_array", [])


def mostrar(titulo, res):
    cols, rows = res
    print(f"== {titulo}\n" + " | ".join(cols))
    for r in rows:
        print(" | ".join("" if v is None else str(v) for v in r))
    print()


def cargar_nodos(ruta):
    txt = pathlib.Path(ruta).read_text(encoding="utf-8")
    nodos = []
    for d in re.split(r"\n---\n", txt):
        m = re.search(r"^id:\s*(\S+)", d, re.M)
        if m:
            nodos.append(yaml.safe_load(d[d.index("id: "):]))
    return nodos


def construir_ctes(nodos, reemplazo):
    """Devuelve (lista de CTE 'alias AS (...)', alias del nodo final que alimenta el output)."""
    de, a = reemplazo
    sw = (lambda s: s.replace(de, a)) if de else (lambda s: s)
    por_id = {n["id"]: n for n in nodos}
    ctes, hechos = [], {}
    pendientes = [n for n in nodos if n["template"] in ("source", "sql")]
    for _ in range(len(pendientes) + 1):
        for n in list(pendientes):
            if n["template"] == "source":
                t = n["config"]["table_source"]["tableName"]
                ctes.append(f"`{n['name']}` AS (SELECT * FROM {sw(t)})"); hechos[n["id"]] = f"`{n['name']}`"; pendientes.remove(n)
            elif all(i["node"] in hechos for i in n.get("input", [])):
                q = n["config"]["query"].replace("\r", "")
                ctes.append(f"`{n['name']}` AS ({sw(q)}\n)"); hechos[n["id"]] = f"`{n['name']}`"; pendientes.remove(n)
    if pendientes:
        raise SystemExit("No se pudo resolver el orden de los nodos (¿hay nodos de otro tipo?): " + ", ".join(p["id"] for p in pendientes))
    salida = next((n for n in nodos if n["template"] == "output"), None)
    if not salida:
        raise SystemExit("El VDP no tiene nodo output")
    return ctes, hechos[salida["input"][0]["node"]], salida["config"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("yaml_md")
    ap.add_argument("--reemplazar", required=True, help="origen=nuevo, p. ej. silver_dev=silver_prod")
    ap.add_argument("--actual", default="")
    ap.add_argument("--referencia", default="")
    ap.add_argument("--nulos", default="")
    ap.add_argument("--audit", default="fecha_ultima_ejecucion,ultima_ejecucion,fecha_creacion,fecha_actualizacion")
    a = ap.parse_args()
    de, nuevo = a.reemplazar.split("=")
    nodos = cargar_nodos(a.yaml_md)
    ctes_a, fin_a, out = construir_ctes(nodos, ("", ""))
    ctes_b, fin_b, _ = construir_ctes(nodos, (de, nuevo))
    print(f"Tabla de salida del VDP: {out.get('catalog')}.{out.get('schema')}.{out.get('table_name')}\n")

    # columnas de la salida (sin ejecutar el cuerpo completo)
    cols, _ = sql(f"WITH {', '.join(ctes_a)} SELECT * FROM {fin_a} LIMIT 0")
    audit = {c.strip().lower() for c in a.audit.split(",") if c}
    cols = [c for c in cols if c.lower() not in audit]
    S = lambda t: "SELECT " + ", ".join(f"CAST({c} AS STRING) AS {c}" for c in cols) + f" FROM {t}"
    base = ", ".join(ctes_a) + f", v_actual AS ({S(fin_a)})"
    # CTE con nombres distintos para la variante nueva: se anidan en una subconsulta
    nueva = f"v_nuevo AS ({S('(WITH ' + ', '.join(ctes_b) + ' SELECT * FROM ' + fin_b + ')')})"
    extra = ""
    if a.actual:
        extra += f", t_actual AS ({S(a.actual)})"
    if a.referencia:
        extra += f", t_ref AS ({S(a.referencia)})"
    W = f"WITH {base}, {nueva}{extra}"
    nul = [c for c in (a.nulos.split(",") if a.nulos else cols) if c in cols]

    def fila(origen, v):
        return (f"SELECT '{origen}' origen, count(*) filas, " +
                ", ".join(f"sum(CASE WHEN {c} IS NULL THEN 1 ELSE 0 END) nulos_{c}" for c in nul) + f" FROM {v}")
    mostrar(f"NULL por columna: origen actual vs {nuevo}", sql(W + " " + fila("actual", "v_actual") + " UNION ALL " + fila(nuevo, "v_nuevo")))

    ex = lambda x, y: f"(SELECT count(*) FROM (SELECT * FROM {x} EXCEPT SELECT * FROM {y}))"
    partes = []
    if a.actual:
        partes.append(f"SELECT 'fidelidad: variante actual vs {a.actual}' cmp, {ex('v_actual','t_actual')} solo_izq, {ex('t_actual','v_actual')} solo_der")
    partes.append(f"SELECT 'cambio de origen: variante {nuevo} vs variante actual' cmp, {ex('v_nuevo','v_actual')}, {ex('v_actual','v_nuevo')}")
    if a.referencia:
        partes.append(f"SELECT 'variante {nuevo} vs {a.referencia}' cmp, {ex('v_nuevo','t_ref')}, {ex('t_ref','v_nuevo')}")
    mostrar("Diferencias (solo conteos)", sql(W + " " + " UNION ALL ".join(partes)))

    if nul:
        def vac(origen, v):
            return (f"SELECT '{origen}' origen, " + ", ".join(
                f"sum(CASE WHEN trim({c})='' THEN 1 ELSE 0 END) vacios_{c}, "
                f"sum(CASE WHEN {c} <> trim(BOTH concat(' ', char(9), char(10), char(13), char(160)) FROM {c}) THEN 1 ELSE 0 END) espacios_borde_{c}"
                for c in nul) + f" FROM {v}")  # sin expresiones regulares: los escapes `\\s` se degradaban a `s` (ver bitácora 2026-11-12)
        mostrar("Textos vacíos y con espacios en los bordes", sql(W + " " + vac("actual", "v_actual") + " UNION ALL " + vac(nuevo, "v_nuevo")))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    main()

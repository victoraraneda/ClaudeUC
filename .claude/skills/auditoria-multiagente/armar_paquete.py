"""Arma el 'paquete de auditoría' de un objeto Gold SIN DATOS: solo esquema, comentarios, tags y la propuesta de documentación.

NO escribe en Databricks ni en ClickUp. Solo SELECT sobre information_schema y lectura de los CSV de la propuesta.
El paquete es el único material que reciben los agentes auditores (ver SKILL.md).

Uso:
  python -I armar_paquete.py --objeto gold_dev.academico.estaciones_regionales
         [--productos productos.csv --columnas columnas.csv] [--salida paquete.md]

Qué incluye:
  1. Esquema real: columnas, tipos, COMMENT y tags actuales (nunca valores de las filas).
  2. Alertas de sensibilidad por nombre de columna (heurística: rut, dv, nombre, correo, teléfono, dirección, nacimiento, género...).
  3. Propuesta de documentación (CSV), con los correos enmascarados como <correo>.
  4. Pre-chequeos deterministas: el reporte de documentar.py sobre esos CSV (errores/advertencias).
  5. Un hueco para pegar el extracto de la tarea ClickUp (lo agrega el hilo principal con las herramientas de ClickUp).
"""
import argparse, csv, json, os, pathlib, re, subprocess, sys, tempfile, time

DB = r"C:\databricks_cli\databricks.exe"
WH = "df8d6251c0eb71da"
ENV = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1")
SENSIBLES = re.compile(r"(^|_)(rut|dv|run|nombre|nombres|apellido|apellidos|correo|email|mail|telefono|fono|celular|direccion|calle|"
                       r"nacimiento|genero|sexo|etnia|discapacidad|salud|pidm|pais_origen|nacionalidad|huella)($|_)", re.I)
CORREO = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
DOC = pathlib.Path(__file__).resolve().parents[1] / "documentar-producto-uc" / "documentar.py"


def api(method, path, body=None):
    args = [DB, "api", method, path, "-p", "DEFAULT"]
    if body is not None:
        tmp = pathlib.Path(tempfile.gettempdir()) / f"aud_{os.getpid()}.json"
        tmp.write_text(json.dumps(body), encoding="utf-8")
        args += ["--json", f"@{tmp}"]
    r = subprocess.run(args, capture_output=True, text=True, env=ENV, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("ERROR CLI: " + r.stderr[:400])
    return json.loads(r.stdout)


def select(sql):
    d = api("post", "/api/2.0/sql/statements", {"warehouse_id": WH, "statement": sql, "wait_timeout": "10s", "format": "JSON_ARRAY"})
    while d["status"]["state"] in ("PENDING", "RUNNING"):
        time.sleep(3)
        d = api("get", f"/api/2.0/sql/statements/{d['statement_id']}")
    if d["status"]["state"] != "SUCCEEDED":
        raise SystemExit("FALLÓ SQL: " + json.dumps(d["status"])[:400])
    return d.get("result", {}).get("data_array", [])


def q(s):
    return "'" + s.replace("'", "''") + "'"


def tabla_md(cabecera, filas):
    out = ["| " + " | ".join(cabecera) + " |", "|" + "---|" * len(cabecera)]
    for f in filas:
        out.append("| " + " | ".join(str(x if x is not None else "").replace("|", "/").replace("\n", " ") for x in f) + " |")
    return "\n".join(out)


def csv_md(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        filas = list(csv.reader(f))
    filas = [[CORREO.sub("<correo>", c) for c in fila] for fila in filas]   # minimización: no se envían correos a los agentes
    return tabla_md(filas[0], filas[1:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--objeto", required=True, help="catalogo.esquema.tabla (solo *_dev o gold_prod)")
    ap.add_argument("--productos", default=""); ap.add_argument("--columnas", default=""); ap.add_argument("--salida", default="")
    a = ap.parse_args()
    cat, esq, obj = a.objeto.split(".")
    if cat.endswith("_prod") and cat != "gold_prod":
        raise SystemExit("Solo se permite *_dev o gold_prod (lectura). Para otros *_prod hay que preguntar al usuario.")
    cols = select(f"SELECT column_name, data_type, coalesce(comment,'') FROM {cat}.information_schema.columns "
                  f"WHERE table_schema={q(esq)} AND table_name={q(obj)} ORDER BY ordinal_position")
    if not cols:
        raise SystemExit("El objeto no existe o no hay permiso.")
    com = select(f"SELECT coalesce(comment,'') FROM {cat}.information_schema.tables WHERE table_schema={q(esq)} AND table_name={q(obj)}")[0][0]
    ttags = select(f"SELECT tag_name, tag_value FROM {cat}.information_schema.table_tags WHERE schema_name={q(esq)} AND table_name={q(obj)} ORDER BY 1")
    ctags = select(f"SELECT column_name, tag_name, tag_value FROM {cat}.information_schema.column_tags WHERE schema_name={q(esq)} AND table_name={q(obj)} ORDER BY 1,2")
    por_col = {}
    for c, t, v in ctags:
        por_col.setdefault(c, []).append(f"{t}={v}")
    sens = [c[0] for c in cols if SENSIBLES.search(c[0])]

    p = [f"# Paquete de auditoría: {a.objeto}", "", "> Contiene solo metadatos (esquema, comentarios, tags y la propuesta). **No hay filas ni valores de muestra.**",
         f"> Generado {time.strftime('%Y-%m-%d %H:%M')} con armar_paquete.py (solo lectura).", "",
         "## 1. Esquema real", f"COMMENT de la tabla: {com or '(vacío)'}", "",
         "Tags de la tabla: " + (", ".join(f"{k}={v}" for k, v in ttags) or "(ninguno)"), "",
         tabla_md(["columna", "tipo", "comentario", "tags"], [(c, t, k, "; ".join(por_col.get(c, []))) for c, t, k in cols]), "",
         "## 2. Alertas de sensibilidad por nombre (heurística, a confirmar)",
         ", ".join(sens) if sens else "(ninguna columna con nombre sensible)", ""]
    if a.productos and a.columnas:
        p += ["## 3. Propuesta de documentación (correos enmascarados)", "### productos", csv_md(a.productos), "### columnas", csv_md(a.columnas), "",
              "## 4. Pre-chequeos deterministas (documentar.py)"]
        r = subprocess.run([sys.executable, "-I", str(DOC), "--productos", a.productos, "--columnas", a.columnas, "--catalogo", cat,
                            "--salida", str(pathlib.Path(tempfile.gettempdir()) / "aud_prechequeo.sql")], capture_output=True, text=True, encoding="utf-8")
        p += ["```", CORREO.sub("<correo>", (r.stdout + r.stderr).strip()), "```", ""]
    else:
        p += ["## 3-4. Propuesta y pre-chequeos", "(sin CSV: no se entregó propuesta)", ""]
    p += ["## 5. Extracto de la tarea ClickUp (spec)", "<<< El hilo principal pega aquí SOLO los campos relevantes de la tarea: ficha, campos requeridos, tags de clasificación. Sin datos personales. >>>", ""]
    texto = CORREO.sub("<correo>", "\n".join(p))   # enmascara también los correos que vengan en los tags del catálogo
    salida = pathlib.Path(a.salida) if a.salida else pathlib.Path(f"paquete_{obj}.md")
    salida.write_text(texto, encoding="utf-8")
    print(f"Paquete escrito en {salida} ({len(texto)} caracteres, {len(cols)} columnas, {len(sens)} con nombre sensible).")


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    main()

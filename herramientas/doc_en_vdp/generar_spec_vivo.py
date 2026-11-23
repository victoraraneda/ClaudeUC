"""Genera la SPEC_APROBADA leyendo la tarea de ClickUp EN VIVO desde Databricks (el token vive en un secret scope; nunca pasa por este equipo).

Uso (PowerShell o Git Bash, con la CLI nueva ya autenticada):
  python -I generar_spec_vivo.py --task-id <id ClickUp> --tabla gold_dev.<esquema>.<tabla> --salida spec.json

Qué hace
1. Arma un notebook temporal en Drafts con el MISMO lector que usa el VDP (lector_clickup.py), lo ejecuta como job serverless de una sola vez y lo borra.
2. El notebook lee la tarea (solo lectura), la parsea y compara las columnas de la tarea con las de la tabla (si se indica --tabla).
3. Escribe spec.json y muestra un RESUMEN (conteos, columnas que faltan o sobran, campos vacíos, hash). No imprime textos de la tarea ni filas.
Notas
- Sin --tabla no compara columnas (útil para un producto nuevo que aún no existe).
- Requiere: CLI en C:\\databricks_cli\\databricks.exe (o --cli), perfil DEFAULT, y el secret scope con el token (por defecto ddc-doc-clickup / clickup_token).
"""
import argparse, json, os, pathlib, subprocess, sys, tempfile, time, uuid

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent

COLA = '''
# COMMAND ----------
import json
TASK = "{task}"
TABLA = "{tabla}"
token = dbutils.secrets.get("{scope}", "{key}").strip()
md, estado, miembros = leer_tarea(TASK, token)
spec = parsear_spec(md, miembros, "https://app.clickup.com/t/" + TASK)
f = spec["ficha"]
reales = [c.name for c in spark.table(TABLA).schema.fields] if TABLA else None
sens = {{}}
for d in spec["columnas"].values():
    k = d["sensibilidad_dato"] or "(vacia)"
    sens[k] = sens.get(k, 0) + 1
res = {{"estado_tarea": estado, "columnas_leidas": len(spec["columnas"]), "ficha_vacia": sorted(k for k, v in f.items() if not v),
       "sensibilidad_por_valor": sens, "descripcion_vacia": sorted(c for c, d in spec["columnas"].items() if not d["descripcion"]),
       "responsable_resuelto": bool(f.get("responsable_tecnico")), "fuentes": f.get("detalle_fuentes"), "clasificacion_producto": f.get("clasificacion_producto"),
       "dominio": f.get("dominio"), "hash": spec["hash"]}}
if reales is not None:
    res["en_tarea_no_en_tabla"] = sorted(c for c in spec["columnas"] if c not in reales)
    res["en_tabla_no_en_tarea"] = sorted(c for c in reales if c not in spec["columnas"])
dbutils.notebook.exit(json.dumps({{"res": res, "spec": spec}}, ensure_ascii=False))
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task-id", required=True); ap.add_argument("--tabla", default=""); ap.add_argument("--salida", required=True)
    ap.add_argument("--scope", default="ddc-doc-clickup"); ap.add_argument("--key", default="clickup_token")
    ap.add_argument("--cli", default=r"C:\databricks_cli\databricks.exe"); ap.add_argument("--perfil", default="DEFAULT")
    ap.add_argument("--drafts", default="/Workspace/Users/victor.araneda@uc.cl/Drafts")
    a = ap.parse_args()
    env = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1", MSYS_NO_PATHCONV="1")
    tmp = pathlib.Path(tempfile.mkdtemp())
    draft = f"{a.drafts}/tmp_generar_spec_{uuid.uuid4().hex[:8]}"

    def cli(*args, body=None):
        cmd = [a.cli, *args, "-p", a.perfil]
        if body is not None:
            f = tmp / "b.json"; f.write_text(json.dumps(body), encoding="utf-8"); cmd += ["--json", "@" + str(f)]
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, encoding="utf-8")
        if r.returncode:
            raise SystemExit("ERROR de la CLI: " + r.stderr[:400])
        return r.stdout

    lector = (AQUI / "lector_clickup.py").read_text(encoding="utf-8")
    lector = lector[lector.index("import hashlib"):].replace('"""', "'''")
    nb = "# Databricks notebook source\n# COMMAND ----------\n\n" + lector + "\n" + COLA.format(task=a.task_id, tabla=a.tabla, scope=a.scope, key=a.key)
    (tmp / "nb.py").write_text(nb, encoding="utf-8")
    cli("workspace", "import", draft, "--file", str(tmp / "nb.py"), "--language", "PYTHON", "--format", "SOURCE", "--overwrite")
    try:
        rid = json.loads(cli("jobs", "submit", "--no-wait", "--output", "json", body={"run_name": "generar spec ClickUp", "tasks": [
            {"task_key": "t", "notebook_task": {"notebook_path": draft, "source": "WORKSPACE"}}]}))["run_id"]
        t0 = time.time()
        while time.time() - t0 < 900:
            s = json.loads(cli("jobs", "get-run", str(rid), "--output", "json"))
            if s["state"].get("life_cycle_state") in ("TERMINATED", "INTERNAL_ERROR", "SKIPPED"):
                break
            time.sleep(10)
        o = json.loads(cli("jobs", "get-run-output", str(s["tasks"][0]["run_id"]), "--output", "json"))
        if o.get("error"):
            raise SystemExit("ERROR en el job: " + o["error"][:500])
        out = json.loads(o["notebook_output"]["result"])
    finally:
        try:
            cli("workspace", "delete", draft)
        except SystemExit as e:
            print("AVISO: no se pudo borrar el notebook temporal:", e)
    pathlib.Path(a.salida).write_text(json.dumps(out["spec"], ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"spec escrita en {a.salida}\n" + json.dumps(out["res"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()

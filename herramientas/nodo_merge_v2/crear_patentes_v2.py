"""Crea `Patentes_v2` en Build: copia del VDP de Patentes (el que paso a produccion) con el nodo de MERGE v3 en su VERSION BASE (no elimina nada).

Pasos: exporta el VDP origen, aplica `parchar_nodo_merge` (base), cambia la tabla de salida a una de ensayo para NO tocar `gold_dev.academico.patentes`,
borra los resultados (outputs) de todas las celdas (podrian traer datos) e importa el notebook como `Patentes_v2` (no sobreescribe nada: falla si ya existe).
Uso: python crear_patentes_v2.py [--tabla gold_dev.security_prueba.patentes_v2] [--solo-local]
"""
import argparse, json, os, pathlib, subprocess, sys, tempfile

import parchar_nodo_merge as p

DB = r"C:\databricks_cli\databricks.exe"
ENV = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1", MSYS_NO_PATHCONV="1")
ORIGEN = "/Workspace/Users/victor.araneda@uc.cl/designer_data_victor/src/Notebook Designer/GOLD/Patentes - VDP.designer.ipynb"
DESTINO = "/Workspace/Productos_de_datos/Build/Patentes_v2.designer.ipynb"
TABLA_ORIGEN = "gold_dev.academico.patentes"


def cli(*args, check=True):
    r = subprocess.run([DB, *args, "-p", "DEFAULT"], capture_output=True, text=True, env=ENV, encoding="utf-8")
    if check and r.returncode:
        raise SystemExit("ERROR CLI: " + (r.stderr or r.stdout)[:500])
    return r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tabla", default="gold_dev.security_prueba.patentes_v2")
    ap.add_argument("--solo-local", action="store_true")
    a = ap.parse_args()
    tmp = pathlib.Path(tempfile.mkdtemp())
    src = tmp / "origen.json"
    cli("workspace", "export", ORIGEN, "--file", str(src))
    nb = json.load(open(src, encoding="utf-8"))
    cambiadas = p.parchar_notebook(nb)
    if len(cambiadas) != 1:
        raise SystemExit(f"se esperaba 1 nodo de MERGE y se parcho {cambiadas}")
    # la tabla de salida: aparece 2 veces en la celda del nodo (encabezado y codigo generado) y en el nodo output si lo hubiera
    n_tabla = 0
    for c in nb["cells"]:
        s = "".join(c.get("source", []))
        if TABLA_ORIGEN in s:
            n_tabla += s.count(TABLA_ORIGEN)
            s = s.replace(TABLA_ORIGEN, a.tabla)
            c["source"] = s.splitlines(keepends=True)
    for c in nb["cells"]:  # sin resultados (podrian traer datos)
        if "outputs" in c:
            c["outputs"] = []
        if "execution_count" in c:
            c["execution_count"] = None
    print(f"nodo de MERGE parchado (celda {cambiadas[0]}); tabla de salida {TABLA_ORIGEN} -> {a.tabla} ({n_tabla} apariciones)")
    salida = tmp / "Patentes_v2.designer.ipynb"
    json.dump(nb, open(salida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("archivo local:", salida)
    if a.solo_local:
        return
    existe = subprocess.run([DB, "workspace", "get-status", DESTINO, "-p", "DEFAULT"], capture_output=True, text=True, env=ENV).returncode == 0
    if existe:
        raise SystemExit("ALTO: ya existe " + DESTINO + " (no se sobreescribe)")
    cli("workspace", "import", DESTINO, "--file", str(salida), "--format", "JUPYTER")
    st = json.loads(cli("workspace", "get-status", DESTINO, "--output", "json"))
    print("importado:", st["path"], "| tipo:", st["object_type"])
    if st["object_type"] != "DESIGNER_FILE":
        print("AVISO: el tipo no es DESIGNER_FILE; revisar antes de usarlo")


if __name__ == "__main__":
    main()

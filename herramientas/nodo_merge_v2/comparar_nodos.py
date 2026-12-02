"""Compara el codigo del nodo python de MERGE de dos VDP (rutas del workspace) y muestra solo las diferencias de codigo (sin outputs).
Solo lectura. Uso:
  python comparar_nodos.py "<ruta A>" "<ruta B>" [--sin-parametros]
Ejemplo (Patentes antes y despues):
  python comparar_nodos.py "/Workspace/Users/victor.araneda@uc.cl/designer_data_victor/src/Notebook Designer/GOLD/Patentes - VDP.designer.ipynb" "/Workspace/Productos_de_datos/Build/Patentes_v2.designer.ipynb"
--sin-parametros: ignora las lineas de tabla, llaves y listas de columnas (para comparar solo la logica entre productos distintos).
"""
import argparse, difflib, json, os, re, subprocess, sys, tempfile

DB = r"C:\databricks_cli\databricks.exe"
ENV = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1", MSYS_NO_PATHCONV="1")


def codigo_nodo(ruta):
    tmp = os.path.join(tempfile.mkdtemp(), "x.json")
    r = subprocess.run([DB, "workspace", "export", ruta, "-p", "DEFAULT", "--file", tmp], capture_output=True, text=True, env=ENV, encoding="utf-8")
    if r.returncode:
        raise SystemExit("ERROR al exportar " + ruta + ": " + (r.stderr or r.stdout)[:300])
    nb = json.load(open(tmp, encoding="utf-8"))
    for c in nb["cells"]:
        s = "".join(c.get("source", []))
        if "COLUMNAS_GOLD" in s and "whenNotMatchedBySourceDelete" in s:
            h = s.split('"""')[1]
            bloque = h.split("code: |")[1].split("\ninput:")[0].split("\ncheckpoint:")[0].lstrip("\n")
            return [l[4:] if l.startswith("    ") else l.lstrip() for l in bloque.splitlines()]
    raise SystemExit("no hay nodo de MERGE en " + ruta)


def sin_parametros(lineas):
    out, dentro = [], False
    for l in lineas:
        if re.match(r"\s*COLUMNAS_GOLD\s*=\s*\[", l):
            dentro = True
        if dentro:
            if "]" in l:
                dentro = False
            continue
        if re.match(r"\s*(table|keys)\s*=", l):
            continue
        out.append(l)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--sin-parametros", action="store_true")
    x = ap.parse_args()
    A, B = codigo_nodo(x.a), codigo_nodo(x.b)
    if x.sin_parametros:
        A, B = sin_parametros(A), sin_parametros(B)
    d = list(difflib.unified_diff([l.rstrip() for l in A], [l.rstrip() for l in B], "A", "B", lineterm="", n=2))
    print(f"A: {len(A)} lineas | B: {len(B)} lineas | lineas de diferencia: {len(d)}")
    print("\n".join(d))


if __name__ == "__main__":
    main()

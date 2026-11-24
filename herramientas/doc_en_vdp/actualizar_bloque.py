"""Actualiza el bloque de documentación de un VDP que YA lo tiene (versión 1.4 o posterior). NO escribe en Databricks.

Para qué sirve (dos casos):
  1) Cambió la spec aprobada (Gobierno aprobó cambios en la tarea de ClickUp):  --spec nueva_spec.json
  2) Salió una versión nueva del bloque (bloque_doc.py): sin --spec, conserva la spec aprobada que el VDP ya traía.

Uso:
  python -I actualizar_bloque.py --vdp <vdp_con_bloque.ipynb> --salida <vdp_actualizado.ipynb> [--spec nueva_spec.json]

Cómo lo hace: lee del propio VDP el task-id, el scope/clave del token, la tabla de avisos y la spec vigente; quita las dos partes del bloque
(definiciones + guardia solo-documentar, y llamada) y vuelve a insertar el bloque actual con agregar_bloque.py. El resto del VDP no se toca.
"""
import argparse, json, pathlib, re, subprocess, sys, tempfile

AQUI = pathlib.Path(__file__).resolve().parent
DEFS = re.compile(r"^ {4}# -+ Documentacion en Unity Catalog \(P-32\).*?(?=^ {4}# -+ Entrada -+$)", re.M | re.S)
LLAM = re.compile(r"^ {4}# -+ Llamada a la documentacion -+$.*?(?=^ {4}# -+ Salida del nodo)", re.M | re.S)
ACTIVA = re.compile(r"\n {4}DOC_ACTIVA = True[^\n]*")


def T(c):
    return "".join(c["source"]) if isinstance(c["source"], list) else c["source"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vdp", required=True); ap.add_argument("--salida", required=True); ap.add_argument("--spec", default=""); ap.add_argument("--avisos", default="", help="cambia la tabla de avisos (p. ej. gold_dev.gobernanza.documentacion_avisos_v2)")
    a = ap.parse_args()
    d = json.load(open(a.vdp, encoding="utf-8"))
    celda = next((c for c in d["cells"] if "Documentacion en Unity Catalog (P-32)" in T(c) and "template: python" in T(c)[:400]), None)
    if celda is None:
        raise SystemExit("El VDP no tiene el bloque de documentación (usar agregar_bloque.py)")
    s = T(celda)
    if "Llamada a la documentacion" not in s:
        raise SystemExit("El bloque es anterior a la v1.4 (sin guardia solo-documentar): partir del VDP original con agregar_bloque.py")
    g = lambda rx, txt=s: re.search(rx, txt).group(1)
    task = g(r'DOC_TASK_ID = "([^"]+)"')
    avisos = g(r'DOC_AVISOS_TABLA = "([^"]+)"')
    scope, key = re.search(r'DOC_SECRET_SCOPE, DOC_SECRET_KEY = "([^"]+)", "([^"]+)"', s).groups()
    spec_txt = pathlib.Path(a.spec).read_text(encoding="utf-8") if a.spec else re.search(r"SPEC_APROBADA = json\.loads\(r'''(.*?)'''\)", s, re.S).group(1)
    spec_txt = json.dumps(json.loads(spec_txt), ensure_ascii=False, indent=1)   # normaliza la sangría (el bloque indenta el JSON al insertarse)
    version_vieja = (re.search(r'DOC_BLOQUE_VERSION = "([^"]+)"', s) or [None, "?"])[1]
    limpio, n1, n2 = s, 0, 0
    limpio, n1 = DEFS.subn("", limpio)
    limpio, n2 = LLAM.subn("", limpio)
    limpio = ACTIVA.sub("", limpio)
    if n1 != 2 or n2 != 2 or "Documentacion en Unity Catalog" in limpio:
        raise SystemExit(f"No se pudo quitar el bloque de forma segura (partes quitadas: {n1}/{n2}, se esperaban 2 y 2). No se escribió nada.")
    celda["source"] = limpio.splitlines(True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp / "base.ipynb").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    (tmp / "spec.json").write_text(spec_txt, encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(AQUI / "agregar_bloque.py"), "--vdp", str(tmp / "base.ipynb"), "--salida", a.salida, "--spec", str(tmp / "spec.json"),
                        "--task-id", task, "--avisos", (a.avisos or avisos), "--secret-scope", scope, "--secret-key", key], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit("agregar_bloque falló: " + (r.stderr or r.stdout)[-400:])
    nuevo = re.search(r'DOC_BLOQUE_VERSION = "([^"]+)"', (AQUI / "bloque_doc.py").read_text(encoding="utf-8")).group(1)
    print(f"Bloque actualizado: v{version_vieja} -> v{nuevo}; spec {'NUEVA' if a.spec else 'conservada'}. Salida: {a.salida}")


if __name__ == "__main__":
    main()

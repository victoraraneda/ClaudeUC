"""Prueba del modo solo-documentar (H6) sobre un nodo python SINTETICO armado con agregar_bloque.py (sin Databricks, sin datos).
Comprueba que con doc_solo=true el nodo documenta pero NO toca los datos (el DataFrame de entrada no recibe ninguna accion) y que sin el parametro
el nodo sigue su flujo normal. Ejecutar: python -I tests/test_solo_documentar.py"""
import json, pathlib, subprocess, sys, tempfile
sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from simulador_spark import FakeSpark, poner_red   # noqa: E402

CODIGO = '''table = "gold_dev.g.t"
    DRY_RUN = False # c
    # ---------------- Entrada ----------------
    df = inputs["data"][0]
    df.count()
    ESCRIBIR = (not DRY_RUN) and (not bool(config.get("is_preview", False)))
    # ---------------- Salida del nodo ----------------
    result = df
    return {"result": result}'''
CELDA = ('"""\nid: python_1\ntemplate: python\ntemplateVersion: 2.0.0\nname: x\nconfig:\n  code: |\n    ' + CODIGO + '\n"""\n\n# generated from the system\n'
         'def run(config, inputs, spark):\n    data = inputs.get("data", [])\n    result = data[0] if data else None\n    ' + CODIGO + "\n")
fallos = 0


def check(n, ok, d=""):
    global fallos
    print(("OK    " if ok else "FALLA ") + n + ("" if ok else f" | {d}"))
    fallos += 0 if ok else 1


tmp = pathlib.Path(tempfile.mkdtemp())
(tmp / "nodo.ipynb").write_text(json.dumps({"cells": [{"cell_type": "code", "source": CELDA.splitlines(True)}], "metadata": {}, "nbformat": 4, "nbformat_minor": 5}), encoding="utf-8")
spec = {"ficha": {"descripcion": "Tabla de prueba.", "objetivo": "Probar.", "granularidad": "Una fila.", "detalle_fuentes": "", "dominio": "academico", "subdominio": "",
                  "data_owner": "A", "data_steward_producto": "B", "data_steward_origen": "C", "responsable_tecnico": "a@b.cl", "clasificacion_producto": "interno",
                  "origen_descripcion": "especificacion", "tarea_origen": "u"},
        "columnas": {"id": {"descripcion": "Identificador.", "sensibilidad_dato": "normal", "origen_descripcion": "especificacion"}}}
(tmp / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
r = subprocess.run([sys.executable, "-I", str(AQUI.parent / "agregar_bloque.py"), "--vdp", str(tmp / "nodo.ipynb"), "--salida", str(tmp / "salida.ipynb"), "--spec", str(tmp / "spec.json"),
                    "--task-id", "tx", "--avisos", "gold_dev.g.avisos"], capture_output=True, text=True, encoding="utf-8")
check("agregar_bloque inserta en el nodo sintetico", r.returncode == 0, r.stderr[-300:] + r.stdout[-200:])
celda = "".join(json.load(open(tmp / "salida.ipynb", encoding="utf-8"))["cells"][0]["source"])
generado = celda[celda.index("# generated from the system"):]
import ast; ast.parse(generado)
check("el codigo generado es Python valido", True)
check("la guardia va ANTES de la Entrada y la llamada ANTES de la Salida",
      generado.index("Modo solo-documentar") < generado.index("# ---------------- Entrada") < generado.index("Llamada a la documentacion") < generado.index("# ---------------- Salida del nodo"))
check("hay dos copias (cabecera YAML y codigo generado)", celda.count("Modo solo-documentar (H6)") == 2, celda.count("Modo solo-documentar (H6)"))


class DFVigilado:
    acciones = 0
    def count(self): DFVigilado.acciones += 1; return 1
    def __getattr__(self, n): DFVigilado.acciones += 1; raise AssertionError("se toco el DataFrame de entrada: " + n)


def correr_nodo(solo, existe=True):
    DFVigilado.acciones = 0
    poner_red(None)
    sp = FakeSpark(); sp.cols = {"id": ""}
    sp.catalog = type("C", (), {"tableExists": staticmethod(lambda t: existe)})()
    sp.table = lambda t: ("TABLA", t)
    class Sec:
        def get(self, *a): raise RuntimeError("sin secreto")
    class W:
        def getAll(self): return {"doc_solo": "true"} if solo else {}
    class DB: secrets = Sec(); widgets = W()
    g = {"dbutils": DB()}
    exec(compile(generado, "nodo", "exec"), g)
    salida = g["run"]({"is_preview": False}, {"data": [DFVigilado()]}, sp)
    return sp, salida


sp, out = correr_nodo(solo=True)
check("solo-documentar: NO se toco el DataFrame de entrada (los nodos anteriores no se ejecutan)", DFVigilado.acciones == 0, DFVigilado.acciones)
check("solo-documentar: se documento (fila de avisos y comentario aplicado)", len(sp.avisos) == 1 and sp.cols["id"] == "Identificador.")
check("solo-documentar: devuelve la tabla existente", out == {"result": ("TABLA", "gold_dev.g.t")}, out)
sp2, out2 = correr_nodo(solo=False)
check("sin el parametro: el flujo normal toca los datos y luego documenta", DFVigilado.acciones == 1 and len(sp2.avisos) == 1, DFVigilado.acciones)
try:
    correr_nodo(solo=True, existe=False); check("solo-documentar con tabla inexistente falla con mensaje claro", False, "no fallo")
except ValueError as e:
    check("solo-documentar con tabla inexistente falla con mensaje claro", "no existe" in str(e), str(e))
print("\nTOTAL fallos:", fallos)
sys.exit(1 if fallos else 0)

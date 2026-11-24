"""Pruebas NEGATIVAS del bloque_doc.py v1.5 (P-32, condicion del consejo: no extrapolar con solo el camino feliz).
Casos: ClickUp caido (dev y prod), sensible sin clasificar, dato personal en la descripcion, tarea cambiada, tabla de avisos
no escribible, columna sensible sin definicion, columnas de la tabla v2. Todo con `spark` simulado, sin datos ni Databricks.
Ejecutar: python -I tests/test_negativas.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import types
_src = (pathlib.Path(__file__).resolve().parent / "test_bloque_doc.py").read_text(encoding="utf-8")
_src = _src[:_src.index("SPEC = spec_de()")]   # solo los helpers (sin ejecutar las pruebas de ese archivo)
T = types.SimpleNamespace(); _g = {"__file__": str(pathlib.Path(__file__).resolve().parent / "test_bloque_doc.py")}
exec(compile(_src, "helpers", "exec"), _g)
T.__dict__.update(_g)
from simulador_spark import FakeSpark

COL = {n: i for i, n in enumerate("fecha_hora ambiente tabla task_id bloque_version modo estado estado_tarea lectura_clickup egreso_clickup "
                                  "hash_aprobada hash_leida sentencias avisos_criticos avisos ejecutado_por".split())}
correr, md_de, spec_de = T.correr, T.md_de, T.spec_de
fallos = 0
def check(n, ok, d=""):
    global fallos
    print(("OK    " if ok else "FALLA ") + n + ("" if ok else f" | {d}")); fallos += 0 if ok else 1
SPEC = spec_de()

# N1 ClickUp caido en dev: aplica la spec aprobada, no se rompe, queda registro completo en la v2
sp = FakeSpark(); av = correr(sp, SPEC, None)
f = av[0]
check("N1 dev sin ClickUp: estado APLICADO_SIN_LECTURA", f[COL["estado"]] == "APLICADO_SIN_LECTURA", f[COL["estado"]])
check("N1 se aplico la spec aprobada (comentario de columna)", sp.cols["id"] == "Identificador.")
check("N1 la fila v2 trae version del bloque, ambiente y quien ejecuta", f[COL["bloque_version"]] == "1.5" and f[COL["ambiente"]] == "dev" and f[COL["ejecutado_por"]], f)
check("N1 la fila tiene las 16 columnas de la v2", len(f) == 16, len(f))

# N2 ClickUp caido en prod: mismo resultado, modo prod
sp = FakeSpark(); av = correr(sp, SPEC, None, tabla="gold_prod.g.t")
check("N2 prod sin ClickUp: aplica la aprobada y registra ambiente prod", av[0][COL["ambiente"]] == "prod" and av[0][COL["estado"]] == "APLICADO_SIN_LECTURA" and sp.cols["id"] == "Identificador.", av[0][:7])

# N3 columna sensible sin clasificar: aviso critico, no se inventa un valor
sp = FakeSpark(); av = correr(sp, spec_de(sens_nombre=""), None)
f = av[0]
check("N3 sensible sin clasificar: avisos_criticos >= 1 y aviso CRITICO", f[COL["avisos_criticos"]] >= 1 and "CRITICO" in f[COL["avisos"]], (f[COL["avisos_criticos"]], f[COL["avisos"]][:120]))
check("N3 no se invento una clasificacion", "sensibilidad_dato" not in sp.ctags.get("nombre", {}), sp.ctags.get("nombre"))
check("N3 el estado refleja las brechas", f[COL["estado"]] == "APLICADO_SIN_LECTURA" or f[COL["estado"]] == "APLICADO_CON_BRECHAS", f[COL["estado"]])

# N4 dato personal (RUT) en la descripcion que viene de la tarea: no se aplica
sp = FakeSpark(); av = correr(sp, SPEC, md_de().replace("| Identificador. |", "| Identificador 12.345.678-5. |"))
check("N4 descripcion con RUT: no se aplica a la columna", "12.345.678" not in sp.cols["id"], sp.cols["id"])
check("N4 queda aviso de la brecha", "BRECHA" in av[0][COL["avisos"]], av[0][COL["avisos"]][:150])

# N5 la tabla de avisos no se puede escribir: la documentacion igual se aplica y no se rompe la carga
class SpSinAvisos(FakeSpark):
    def createDataFrame(self, rows, schema): raise RuntimeError("sin permiso en la tabla de avisos")
sp = SpSinAvisos()
try:
    correr(sp, SPEC, md_de()); ok = True
except Exception as e:
    ok = False; print("excepcion:", e)
check("N5 tabla de avisos no escribible: no propaga el error", ok)
check("N5 la documentacion se aplico igual", sp.cols["id"] == "Identificador.", sp.cols)

# N6 tarea cambiada en dev (alguien edita la descripcion): dev aplica lo leido y el hash difiere
sp = FakeSpark(); av = correr(sp, SPEC, md_de().replace("Tabla de prueba.", "Tabla de prueba MODIFICADA."))
f = av[0]
check("N6 dev con tarea cambiada: hash leido distinto del aprobado", f[COL["hash_leida"]] and f[COL["hash_leida"]] != f[COL["hash_aprobada"]], (f[COL["hash_aprobada"]], f[COL["hash_leida"]]))
check("N6 dev aplica lo leido", "MODIFICADA" in sp.tcom, sp.tcom[:60])

# N7 prod con tarea cambiada: se aplica la aprobada y queda PENDIENTE_REAPROBACION
sp = FakeSpark(); av = correr(sp, SPEC, md_de().replace("Tabla de prueba.", "Tabla de prueba MODIFICADA."), tabla="gold_prod.g.t")
check("N7 prod con tarea cambiada: PENDIENTE_REAPROBACION y NO aplica lo editado", av[0][COL["estado"]] == "PENDIENTE_REAPROBACION" and "MODIFICADA" not in sp.tcom, (av[0][COL["estado"]], sp.tcom[:50]))

# N8 columna sensible que no esta en la spec: critico, conserva el valor vigente
class SpExtra(FakeSpark):
    def __init__(self): super().__init__(); self.cols["rut_estudiante"] = ""
sp = SpExtra(); av = correr(sp, SPEC, None)
check("N8 columna sensible sin definicion: CRITICO", av[0][COL["avisos_criticos"]] >= 1 and "rut_estudiante" in av[0][COL["avisos"]], av[0][COL["avisos"]][:160])

print("TOTAL fallos negativas:", fallos)
sys.exit(1 if fallos else 0)

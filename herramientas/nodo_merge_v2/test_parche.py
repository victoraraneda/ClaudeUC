"""Pruebas locales del parche v3 (sin Spark ni Databricks).
Uso: python test_parche.py <notebook1.json> [<notebook2.json> ...]   (exports .designer.ipynb en JSON)
Comprueba, por cada notebook: (1) el parche base se aplica y el codigo compila, (2) la version de limpieza compila y trae la lista, (3) es idempotente,
(4) el bloque de columnas sobrantes se comporta bien con un spark simulado: por defecto no elimina nada, con limpieza elimina solo lo aprobado en UN solo ALTER,
exige ACTIVAR_COLUMN_MAPPING, rechaza columnas del contrato, ignora nombres inexistentes y respeta DRY_RUN."""
import ast
import json
import re
import sys
import textwrap

import parchar_nodo_merge as p

errores = []


def check(cond, msg):
    print(("  OK  " if cond else "  FALLA ") + msg)
    if not cond:
        errores.append(msg)


def codigo_encabezado(src):
    h = src.split('"""')[1]
    bloque = h.split("code: |")[1].split("\ninput:")[0].split("\ncheckpoint:")[0].lstrip("\n")
    # el bloque YAML esta indentado exactamente 4 espacios; algunas listas traen lineas con menos sangria
    return "\n".join(l[4:] if l.startswith("    ") else l.lstrip() for l in bloque.splitlines()) + "\n"


def codigo_generado(src):
    # el cuerpo de run() ya viene indentado; se envuelve en la funcion para compilarlo
    cuerpo = src.split('"""', 2)[2].split("def run(", 1)[1]
    return "def run(" + cuerpo


class Campo:
    def __init__(self, n):
        self.name = n


class Esquema:
    def __init__(self, cols):
        self.fields = [Campo(c) for c in cols]


class Tabla:
    def __init__(self, cols):
        self.schema = Esquema(cols)


class Fila(list):
    pass


class Res:
    def __init__(self, filas):
        self.filas = filas

    def collect(self):
        return self.filas


class SparkFalso:
    def __init__(self, cols, mapping):
        self.cols = cols
        self.mapping = mapping
        self.sentencias = []

    def table(self, nombre):
        return Tabla(self.cols)

    def sql(self, s):
        self.sentencias.append(s)
        if s.startswith("SHOW TBLPROPERTIES"):
            return Res([Fila(["delta.columnMapping.mode", self.mapping])] if self.mapping else [])
        return Res([])


def extraer_bloque(codigo):
    ini = re.search(r"^[ ]*# -{16} Columnas sobrantes", codigo, re.M).start()
    fin = re.compile(r"^[ ]*if DRY_RUN:", re.M).search(codigo, ini).start()
    return textwrap.dedent(codigo[ini:fin])


def correr(bloque, cols, mapping, dry=False, drop=False, activar=False, lista=()):
    s = SparkFalso(cols, mapping)
    env = dict(table="gold_dev.academico.t", COLUMNAS_GOLD=["id", "huella_registro", "x"], FC="fecha_creacion", FA="fecha_actualizacion",
               DRY_RUN=dry, DROP_EXTRA=drop, ACTIVAR_COLUMN_MAPPING=activar, COLUMNAS_A_ELIMINAR=list(lista), spark=s)
    exc = None
    try:
        exec(bloque, env)
    except Exception as e:  # noqa
        exc = e
    return s.sentencias, exc


def alters(s):
    return [z for z in s if z.startswith("ALTER")]


for ruta in sys.argv[1:]:
    print("=====", ruta)
    nb = json.load(open(ruta, encoding="utf-8"))
    copia = json.loads(json.dumps(nb))
    cambiadas = p.parchar_notebook(copia)
    check(len(cambiadas) == 1, f"se parcho 1 celda (celdas: {cambiadas})")
    if not cambiadas:
        continue
    src = "".join(copia["cells"][cambiadas[0]]["source"])
    clave = p.tabla_de_celda(src)
    for nombre, f in (("encabezado", codigo_encabezado), ("generado", codigo_generado)):
        cod = f(src)
        try:
            ast.parse(cod)
            ok = True
        except SyntaxError as e:
            ok = False
            print("     ", e)
        check(ok, f"el codigo base del {nombre} compila")
        check(all(x in cod for x in ("DROP_EXTRA = False", "ACTIVAR_COLUMN_MAPPING = False", "COLUMNAS_A_ELIMINAR = []", "cond_cambio", "sort_array", "DROP COLUMNS", "not in (FC, FA)")),
              f"el {nombre} base trae los parametros seguros y las piezas nuevas")
        check("NOT (t.`{HUELLA}` <=> s.`{HUELLA}`)\", set=upd_cambio" not in cod, f"el {nombre} ya no actualiza solo por huella")
        check("range(0, len(" not in cod and cod.count("DROP COLUMNS") == 1, f"el {nombre} elimina con un solo ALTER (sin lotes)")
    check(p.parchar_notebook(json.loads(json.dumps(copia))) == [], "idempotente: parchar dos veces la base no cambia nada")

    # version de limpieza
    aprobadas = ["viejo_a", "viejo_b", "otra_c"]
    lim = json.loads(json.dumps(nb))
    check(len(p.parchar_notebook(lim, {clave: aprobadas})) == 1, "la version de limpieza se aplica")
    srcl = "".join(lim["cells"][p.parchar_notebook(json.loads(json.dumps(nb)), {clave: aprobadas})[0]]["source"])
    for nombre, f in (("encabezado", codigo_encabezado), ("generado", codigo_generado)):
        cod = f(srcl)
        try:
            ast.parse(cod)
            ok = True
        except SyntaxError as e:
            ok = False
            print("     ", e)
        check(ok, f"el codigo de limpieza del {nombre} compila")
        check("DROP_EXTRA = True" in cod and "ACTIVAR_COLUMN_MAPPING = True" in cod and all(f'"{c}"' in cod for c in aprobadas), f"la limpieza del {nombre} activa los parametros y trae la lista")
    try:
        p.parchar_notebook(json.loads(json.dumps(nb)), {"otra.tabla": ["x"]})
        check(False, "una tabla ausente del archivo de limpieza debe fallar")
    except ValueError:
        check(True, "una tabla ausente del archivo de limpieza falla (no limpia a ciegas)")

    # comportamiento del bloque con un spark simulado
    bloque = extraer_bloque(codigo_encabezado(src))
    base = ["id", "huella_registro", "x", "fecha_creacion", "fecha_actualizacion"]
    s1, e1 = correr(bloque, base + ["viejo_a", "viejo_b"], "id")
    check(e1 is None and not alters(s1), "version base: con sobrantes NO elimina nada")
    s2, e2 = correr(bloque, base + ["viejo_a", "viejo_b", "otra_c"], "id", drop=True, lista=aprobadas)
    check(e2 is None and len(alters(s2)) == 1 and "DROP COLUMNS (`viejo_a`, `viejo_b`, `otra_c`)" in alters(s2)[0], "limpieza: elimina las aprobadas con UN solo ALTER")
    s3, e3 = correr(bloque, base + ["viejo_a", "no_aprobada"], "id", drop=True, lista=["viejo_a"])
    check(e3 is None and len(alters(s3)) == 1 and "no_aprobada" not in alters(s3)[0], "una columna sobrante que no esta en la lista nunca se elimina")
    s4, e4 = correr(bloque, base + ["viejo_a"], None, drop=True, activar=False, lista=["viejo_a"])
    check(e4 is not None and "ACTIVAR_COLUMN_MAPPING" in str(e4) and not alters(s4), "sin column mapping y sin ACTIVAR: falla antes de escribir")
    s5, e5 = correr(bloque, base + ["viejo_a"], None, drop=True, activar=True, lista=["viejo_a"])
    check(e5 is None and any("SET TBLPROPERTIES" in z for z in s5) and any("DROP COLUMNS" in z for z in s5), "con ACTIVAR: activa column mapping y elimina")
    s6, e6 = correr(bloque, base + ["viejo_a"], "id", drop=True, lista=["viejo_a", "huella_registro"])
    check(e6 is not None and "contrato" in str(e6) and not alters(s6), "una columna del contrato en la lista: falla antes de escribir")
    s7, e7 = correr(bloque, base + ["viejo_a"], "id", dry=True, drop=True, lista=["viejo_a"])
    check(e7 is None and not alters(s7), "DRY_RUN: no ejecuta ALTER")
    s8, e8 = correr(bloque, base, "id", drop=True, lista=["viejo_a"])
    check(e8 is None and not alters(s8), "lista con una columna que ya no existe: no hace nada (idempotente)")
    s9, e9 = correr(bloque, base + ["c%d" % i for i in range(120)], "id", drop=True, lista=["c%d" % i for i in range(120)])
    check(e9 is None and len(alters(s9)) == 1 and not any(c in alters(s9)[0] for c in ("`id`", "`huella_registro`", "`fecha_creacion`")), "120 columnas: un solo ALTER y sin tocar llaves, huella ni fechas")
    s10, e10 = correr(bloque, base + ["viejo_a"], "id", drop=False, lista=["viejo_a"])
    check(e10 is None and not alters(s10), "DROP_EXTRA=False con lista aprobada: no elimina (la limpieza es explicita)")

print()
print("RESULTADO:", "TODO OK" if not errores else f"{len(errores)} fallas")
sys.exit(1 if errores else 0)

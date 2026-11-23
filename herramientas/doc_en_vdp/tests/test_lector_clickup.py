"""Prueba del parser contra el texto (recortado) de la tarea de estaciones_regionales y contra la spec ya aprobada (CSV).
Ejecutar: python -I tests/test_lector_clickup.py"""
import csv, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import lector_clickup as L
sys.stdout.reconfigure(encoding="utf-8")
R = pathlib.Path(__file__).resolve().parents[3]
md = (pathlib.Path(__file__).parent / "tarea_estaciones_regionales.md").read_text(encoding="utf-8")
miembros = {"Belén Zelada Alzamora": "belen.zelada@uc.cl", "Otra Persona": "otra@uc.cl"}
spec = L.parsear_spec(md, miembros, "https://app.clickup.com/t/86b8tqvf1")
csvp = list(csv.DictReader(open(R / "documentacion/academico.estaciones_regionales/productos.csv", encoding="utf-8-sig")))[0]
csvc = {r["columna"]: r for r in csv.DictReader(open(R / "documentacion/academico.estaciones_regionales/columnas.csv", encoding="utf-8-sig"))}
fallos = 0


def check(nombre, ok, detalle=""):
    global fallos
    print(("OK    " if ok else "FALLA ") + nombre + ("" if ok else f" | {detalle}"))
    fallos += 0 if ok else 1


for k in ("descripcion", "objetivo", "dominio", "data_owner", "data_steward_producto", "data_steward_origen", "responsable_tecnico",
          "clasificacion_producto", "origen_descripcion", "tarea_origen"):
    esperado = L._snake(csvp[k]) if k in ("dominio", "clasificacion_producto", "origen_descripcion") else csvp[k]
    check(f"ficha.{k}", spec["ficha"][k] == esperado, f"{spec['ficha'][k]!r} != {esperado!r}")
check("ficha.granularidad (texto aprobado)", spec["ficha"]["granularidad"].startswith(csvp["granularidad"][:80]), spec["ficha"]["granularidad"][:100])
check("ficha.subdominio vacío (la tarea aún no lo trae)", spec["ficha"]["subdominio"] == "")
check("ficha.detalle_fuentes compuesto de las tablas de la tarea",
      spec["ficha"]["detalle_fuentes"] == "Airtable VRIP (capa Silver): silver_dev.rcer.roles_rcer, silver_dev.rcer.centros_y_estaciones_regionales_uc",
      spec["ficha"]["detalle_fuentes"])
check("14 columnas leídas", len(spec["columnas"]) == 14, len(spec["columnas"]))
for c, r in csvc.items():
    d = spec["columnas"].get(c)
    check(f"columna {c}", bool(d) and d["descripcion"] == r["descripcion"] and d["sensibilidad_dato"] == r["sensibilidad_dato"], d)
# casos negativos del parser
s2 = L.parsear_spec("texto sin plantilla", miembros)
check("tarea sin plantilla: ficha vacía y sin columnas (no inventa)", not s2["columnas"] and not s2["ficha"]["descripcion"])
s3 = L.parsear_spec(md, {"Ana Pérez": "a@uc.cl", "Belén Zelada Alzamora": "b1@uc.cl", "Belén Zelada Soto": "b2@uc.cl"})
check("responsable ambiguo: correo vacío (no adivina)", s3["ficha"]["responsable_tecnico"] == "")
s4 = L.parsear_spec(md, {})
check("sin lista de miembros: correo vacío", s4["ficha"]["responsable_tecnico"] == "")
check("cada columna trae su sensibilidad (sin fallback de la tabla)", all(v["sensibilidad_dato"] in ("normal", "personal") for v in spec["columnas"].values()))
md_sin_sens = md.replace("| Clasificación de sensibilidad |", "| Otra cosa |")
s5 = L.parsear_spec(md_sin_sens, miembros)
check("sin columna de sensibilidad en la tabla: no se leen columnas (no se copia la de la tabla)", not s5["columnas"])
check("el hash es estable", L.parsear_spec(md, miembros, "https://app.clickup.com/t/86b8tqvf1")["hash"] == spec["hash"])
# --- segundo formato de plantilla (tarea Personas): "Clasificación del dato", "Tipo de origen", enlaces mailto ---
md2 = """| Atributo | Valor |
| ---| --- |
| Descripción del producto | Tabla maestra de ejemplo. |
| Objetivo del producto | Objetivo de ejemplo. |
| Dominio de datos | Funcionario |
| Data Owner | Director/a de Personas, DPP |
| Data Steward de origen | Subdirector/a X |
| Data Steward del producto | Analista Y |
| Responsable técnico | [belen.zelada@uc.cl](mailto:belen.zelada@uc.cl) |
| Clasificación del producto | Confidencial |

Tablas

| \\# | Nombre fuente | Tipo de origen | Capa de ingesta | Descripción |
| ---| ---| ---| ---| --- |
| 1 | employees | Tabla (silver\\_dev.buk) | Silver | x |
| 2 | pers | Tabla (silver\\_dev.uc\\_banner) | Silver | x |

¿Qué representa una fila en esta tabla? Una persona. ¿Qué SÍ entra en la tabla? Todas.

| Campo | Tipo | Descripción | Regla de negocio / transformación | Clasificación del dato | Tag de clasificación |
| ---| ---| ---| ---| ---| --- |
| id\\_buk | STRING | Identificador en BUK | x | Normal | normal |
| rut\\_funcionario | STRING | RUT del funcionario | x | Personal | personal |
| orientacion | STRING | Dato de ejemplo | x | Sensible |  |
"""
s6 = L.parsear_spec(md2, {})
check("formato 2: correo tomado del enlace mailto sin lista de miembros", s6["ficha"]["responsable_tecnico"] == "belen.zelada@uc.cl", s6["ficha"]["responsable_tecnico"])
check("formato 2: 3 columnas con 'Clasificación del dato'", set(s6["columnas"]) == {"id_buk", "rut_funcionario", "orientacion"}, list(s6["columnas"]))
check("formato 2: sensibilidad normal/personal/sensible", [s6["columnas"][c]["sensibilidad_dato"] for c in ("id_buk", "rut_funcionario", "orientacion")] == ["normal", "personal", "sensible"])
check("formato 2: fuentes con 'Tipo de origen' compuestas como catalogo.esquema.tabla", s6["ficha"]["detalle_fuentes"] == "capa Silver: silver_dev.buk.employees, silver_dev.uc_banner.pers", s6["ficha"]["detalle_fuentes"])
check("formato 2: dominio y clasificación en snake_case", s6["ficha"]["dominio"] == "funcionario" and s6["ficha"]["clasificacion_producto"] == "confidencial")
print("\nTOTAL fallos:", fallos)
sys.exit(1 if fallos else 0)

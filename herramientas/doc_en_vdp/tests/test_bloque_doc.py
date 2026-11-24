"""Prueba local del bloque_doc.py con un `spark` simulado en memoria (sin Databricks, sin ClickUp real, sin datos).
Cubre H2 (releer estado tras aplicar), H8 (estados), H9 (fallo por sentencia + registro siempre), H3 (freno de rebajas) y H5 (valor previo y reversa).
Ejecutar: python -I tests/test_bloque_doc.py"""
import io, json, pathlib, re, sys, urllib.error, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent.parent
lector = (AQUI / "lector_clickup.py").read_text(encoding="utf-8")
lector = lector[lector.index("import hashlib"):].replace('"""', "'''")
FICHA = {"descripcion": "Tabla de prueba.", "objetivo": "Probar el bloque.", "granularidad": "Una fila por elemento.", "detalle_fuentes": "", "dominio": "academico",
         "subdominio": "", "data_owner": "Rol A", "data_steward_producto": "Rol B", "data_steward_origen": "Rol C", "responsable_tecnico": "a@b.cl",
         "clasificacion_producto": "interno", "origen_descripcion": "especificacion", "tarea_origen": "https://app.clickup.com/t/x"}


def spec_de(sens_id="normal", sens_nombre="personal"):
    return {"ficha": dict(FICHA), "columnas": {"id": {"descripcion": "Identificador.", "sensibilidad_dato": sens_id, "origen_descripcion": "especificacion"},
                                               "nombre": {"descripcion": "Nombre.", "sensibilidad_dato": sens_nombre, "origen_descripcion": "especificacion"}}}


def md_de(sens_id="Normal", sens_nombre="Personal", clasif="Interno"):
    return ("| Atributo | Valor |\n| --- | --- |\n| Descripción del producto | Tabla de prueba. |\n| Objetivo del producto | Probar el bloque. |\n| Dominio de datos | Academico |\n"
            "| Data Owner | Rol A |\n| Data Steward del producto | Rol B |\n| Data Steward de origen | Rol C |\n| Responsable técnico | a@b.cl |\n"
            f"| Clasificación del producto | {clasif} |\n\n¿Qué representa una fila en esta tabla? Una fila por elemento. ¿Qué SÍ entra? Todo.\n\n"
            "| Campo | Tipo | Descripción | Regla | Clasificación de sensibilidad |\n| --- | --- | --- | --- | --- |\n"
            f"| id | STRING | Identificador. | x | {sens_id} |\n| nombre | STRING | Nombre. | x | {sens_nombre} |\n")


def armar(spec):
    f = (AQUI / "bloque_doc.py").read_text(encoding="utf-8")
    return (f.replace("{{LECTOR}}", lector).replace("{{SPEC_JSON}}", json.dumps(spec)).replace("{{TASK_ID}}", "tx").replace("{{AVISOS_TABLA}}", "gold_dev.g.avisos")
            .replace("{{SECRET_SCOPE}}", "s").replace("{{SECRET_KEY}}", "k"))


fallos = 0


def check(n, ok, d=""):
    global fallos
    print(("OK    " if ok else "FALLA ") + n + ("" if ok else f" | {d}"))
    fallos += 0 if ok else 1


from simulador_spark import FakeDF, Res, FakeSpark, FakeResp, poner_red


def correr(spark, spec, md=None, tabla="gold_dev.g.t"):
    poner_red(md)
    class Sec:
        def get(self, *a):
            if md is None: raise RuntimeError("sin secreto")
            return "tok"
    class DB: secrets = Sec(); widgets = None
    g = {"spark": spark, "dbutils": DB(), "ESCRIBIR": True, "DOC_ACTIVA": True, "table": tabla}
    exec(compile(armar(spec), "bloque", "exec"), g)
    return spark.avisos


SPEC = spec_de()
# 1. Sin lectura de ClickUp (H8) y comillas invertidas (H9)
sp = FakeSpark(); av = correr(sp, SPEC)
check("1.ª corrida: se registra una fila", len(av) == 1)
check("1.ª corrida: estado APLICADO_SIN_LECTURA (H8)", av[0][6] == "APLICADO_SIN_LECTURA", av[0][6] if av else "")
check("1.ª corrida: aplicó sentencias", av[0][12] > 0, av[0][12])
check("nombres con comillas invertidas (H9)", all("`" in s for s in sp.ejecutadas))
n0 = len(sp.ejecutadas); av2 = correr(sp, SPEC)
check("2.ª corrida: 0 sentencias (idempotente)", len(sp.ejecutadas) == n0 and av2[1][12] == 0, av2[1][12])
# 2. Fallos (H9) y comprobación posterior real (H2)
sp3 = FakeSpark(falla_col="nombre"); av3 = correr(sp3, SPEC)
check("fallo en una sentencia: se aplican las demás", sp3.cols["id"] == "Identificador." and sp3.ttags.get("dominio") == "academico")
check("fallo en una sentencia: APLICADO_PARCIAL con registro y aviso", len(av3) == 1 and av3[0][6] == "APLICADO_PARCIAL" and "ERROR_SENTENCIA" in av3[0][14])
sp4 = FakeSpark(ignora_tag_col="nombre"); av4 = correr(sp4, SPEC)
check("estado real distinto de la spec tras aplicar: se detecta (H2)", av4[0][6] == "APLICADO_PARCIAL" and "VERIFICAR" in av4[0][14])


class SpRota(FakeSpark):
    def sql(self, s):
        if "information_schema.columns" in s: raise RuntimeError("information_schema caido")
        return super().sql(s)


sp5 = SpRota(); av5 = correr(sp5, SPEC)
check("error inicial: se registra ERROR_DOC", len(av5) == 1 and av5[0][6] == "ERROR_DOC", av5)
# 3. Lectura en vivo OK y H3: la rebaja de sensibilidad se bloquea
sp6 = FakeSpark(); av6 = correr(sp6, SPEC, md_de())
check("lectura en vivo OK", av6[0][8] == "OK", av6[0][8])
check("1.ª aplicación: id=normal, nombre=personal", sp6.ctags["id"]["sensibilidad_dato"] == "normal" and sp6.ctags["nombre"]["sensibilidad_dato"] == "personal")
av7 = correr(sp6, SPEC, md_de(sens_nombre="Normal"))   # alguien edita la tarea y baja nombre: personal -> normal
check("H3: la rebaja editada en la tarea NO se aplica", sp6.ctags["nombre"]["sensibilidad_dato"] == "personal", sp6.ctags["nombre"])
check("H3: queda el aviso REBAJA_BLOQUEADA y el estado con brechas", "REBAJA_BLOQUEADA" in av7[1][14] and av7[1][6] == "APLICADO_CON_BRECHAS", av7[1][6])
av8 = correr(sp6, SPEC, md_de(sens_nombre="Sensible"))   # subir SÍ se permite
check("H3: subir la clasificación sí se aplica", sp6.ctags["nombre"]["sensibilidad_dato"] == "sensible")
sp9 = FakeSpark(); correr(sp9, SPEC, md_de())
correr(sp9, spec_de(sens_nombre="normal"), md_de(sens_nombre="Normal"))   # la spec APROBADA ya trae el valor más bajo: rebaja aprobada
check("H3: una rebaja que la spec aprobada ya trae SÍ se aplica", sp9.ctags["nombre"]["sensibilidad_dato"] == "normal", sp9.ctags["nombre"])
sp10 = FakeSpark(); correr(sp10, SPEC, md_de())
correr(sp10, SPEC, md_de(clasif="Publico"))
check("H3: rebaja de clasificacion_producto bloqueada", sp10.ttags.get("clasificacion_producto") == "interno", sp10.ttags.get("clasificacion_producto"))
# 4. H5: valor previo y reversa
sp11 = FakeSpark(); sp11.cols["id"] = "Comentario viejo"; sp11.ctags["id"] = {"sensibilidad_dato": "personal"}
correr(sp11, spec_de(sens_id="normal"), md_de(sens_id="Normal"))   # la spec aprobada trae normal: rebaja aprobada
pr = sp11.previo
check("H5: guarda filas de valor previo", len(pr) > 0, len(pr))
fila_c = [r for r in pr if r[3] == "id" and r[4] == "comment"]
check("H5: guarda el comentario previo de la columna", fila_c and fila_c[0][5] == "Comentario viejo", fila_c)
fila_t = [r for r in pr if r[3] == "id" and r[4] == "tags"]
check("H5: la reversa restaura el tag previo y quita el que no existía", fila_t and "personal" in fila_t[0][5] and "UNSET TAGS" in fila_t[0][7], fila_t)
fila_tabla = [r for r in pr if r[2] == "TABLA" and r[4] == "tags"]
check("H5: tags nuevos de la tabla se revierten con UNSET", fila_tabla and "UNSET TAGS" in fila_tabla[0][7])
antes_ctags, antes_cols = json.dumps(sp11.ctags, sort_keys=True), dict(sp11.cols)
for r in pr:
    sp11.sql(r[7])   # ejecutar la reversa guardada
check("H5: ejecutar las reversas devuelve el estado original", sp11.cols["id"] == "Comentario viejo" and sp11.ctags.get("id", {}).get("sensibilidad_dato") == "personal"
      and not sp11.ttags and sp11.cols["nombre"] == "" and not sp11.ctags.get("nombre"), (sp11.cols, sp11.ctags, sp11.ttags))
# 5. Sin permiso para guardar el previo: se aplica y se avisa (decisión del usuario: solo avisar)
sp12 = FakeSpark(sin_previo=True); av12 = correr(sp12, SPEC, md_de())
check("sin respaldo posible: se aplica y avisa", sp12.cols["id"] == "Identificador." and "valor previo" in av12[0][14] and av12[0][6] == "APLICADO_CON_BRECHAS", av12[0][6])
# 6. Modo prod (sin simulacion: el modo sale solo del catalogo): aplica la spec APROBADA aunque la tarea cambie, y avisa
sp13 = FakeSpark(); av13 = correr(sp13, SPEC, md_de(sens_nombre="Sensible"), tabla="gold_prod.g.t")
check("prod: modo prod, se aplica la spec aprobada (no la editada)", av13[0][5] == "prod" and sp13.ctags["nombre"]["sensibilidad_dato"] == "personal", (av13[0][5], sp13.ctags.get("nombre")))
check("prod: tarea cambiada -> PENDIENTE_REAPROBACION", av13[0][6] == "PENDIENTE_REAPROBACION", av13[0][6])
check("el bloque ya no tiene codigo de simulacion", not any(x in (AQUI / "bloque_doc.py").read_text(encoding="utf-8") for x in ("DOC_SIMULACION", "doc_caso", "modo_prod_", "rol_academico")))
print("\nTOTAL fallos:", fallos)
sys.exit(1 if fallos else 0)

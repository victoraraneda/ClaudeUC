# ---------------- Documentacion en Unity Catalog (P-32): tarea ClickUp -> COMMENT y tags ----------------
# Se ejecuta DESPUES de crear/actualizar la tabla y solo en una carga real (nunca en vista previa ni en DRY_RUN).
# Un error de este bloque NO deshace la carga: se captura y se informa como estado en la tabla de avisos.
# Dev: se documenta con lo leido de la tarea ClickUp (si no se puede leer, con la spec aprobada y se avisa).
# Prod: se aplica SPEC_APROBADA (viaja en el commit del VDP); ClickUp en vivo solo sirve para avisar de cambios.
import json, re, hashlib, copy, datetime
DOC_TASK_ID = "{{TASK_ID}}"
DOC_AVISOS_TABLA = "{{AVISOS_TABLA}}"
DOC_SECRET_SCOPE, DOC_SECRET_KEY = "{{SECRET_SCOPE}}", "{{SECRET_KEY}}"   # donde vive el token de ClickUp (cuenta de servicio)
DOC_BLOQUE_VERSION = "1.5"   # sube cuando cambia este bloque; permite detectar VDP con una version antigua (hallazgo H4 del consejo 2026-11-23)
DOC_PREVIO_TABLA = DOC_AVISOS_TABLA.rsplit(".", 1)[0] + ".documentacion_previo"   # valores anteriores y sentencias de reversa (H5), en el mismo esquema que los avisos
{{LECTOR}}
SPEC_APROBADA = json.loads(r'''{{SPEC_JSON}}''')
DOC_ESTADOS_TAREA_OK = ("doc", "gobd gate", "paso a prod", "qa prod", "complete")   # estados de ClickUp desde los que tiene sentido documentar


def _doc_registrar(tabla, modo, estado, lectura, egreso, h_aprob, h_leida, n_sent, avisos, estado_tarea="", criticos=0):
    # Escribe SIEMPRE una fila en la tabla de avisos v2 (tambien cuando la documentacion falla). Devuelve True si pudo escribir.
    # (sin docstring con triples comillas dobles: romperian la cabecera YAML del nodo)
    try:
        try:
            quien = str(spark.sql("select current_user()").first()[0])
        except Exception:
            quien = "desconocido"
        cols = ("fecha_hora timestamp, ambiente string, tabla string, task_id string, bloque_version string, modo string, estado string, "
                "estado_tarea string, lectura_clickup string, egreso_clickup string, hash_aprobada string, hash_leida string, sentencias int, "
                "avisos_criticos int, avisos string, ejecutado_por string")
        spark.sql(f"CREATE TABLE IF NOT EXISTS {DOC_AVISOS_TABLA} ({cols.upper().replace(' TIMESTAMP', ' TIMESTAMP')})".replace(cols.upper(), cols))
        spark.createDataFrame([(datetime.datetime.now(), modo, tabla, DOC_TASK_ID, DOC_BLOQUE_VERSION, modo, estado, estado_tarea, lectura, egreso,
                                h_aprob, h_leida, n_sent, criticos, json.dumps([f"{a}: {b}" for a, b in avisos], ensure_ascii=False), quien)],
                              cols).write.mode("append").saveAsTable(DOC_AVISOS_TABLA)
        return True
    except Exception as e:
        print(f"[doc][AVISO] no se pudo escribir la tabla de avisos: {type(e).__name__}")
        return False


def _doc_guardar_previo(tabla, sent):
    # H5: ANTES de aplicar, guarda el valor vigente de cada elemento que se va a cambiar y la sentencia para volver atras.
    # Devuelve True si quedo guardado (o no habia nada que guardar).
    if not sent:
        return True
    try:
        spark.sql(f"CREATE TABLE IF NOT EXISTS {DOC_PREVIO_TABLA} (fecha_hora TIMESTAMP, tabla STRING, objeto STRING, columna STRING, elemento STRING, "
                  f"valor_previo STRING, valor_nuevo STRING, rollback_sql STRING)")
        ahora = datetime.datetime.now()
        filas = [(ahora, tabla, s["objeto"], s["columna"], s["elemento"], s["previo"], s["nuevo"], s["rollback"]) for s in sent]
        spark.createDataFrame(filas, "fecha_hora timestamp, tabla string, objeto string, columna string, elemento string, valor_previo string, "
                                     "valor_nuevo string, rollback_sql string").write.mode("append").saveAsTable(DOC_PREVIO_TABLA)
        return True
    except Exception as e:
        print(f"[doc][AVISO] no se pudo guardar el valor previo: {type(e).__name__}")
        return False


def _doc_en_unity_catalog(tabla):
    VOCAB = {"clasificacion_producto": {"publico", "interno", "confidencial"},
             "sensibilidad_dato": {"normal", "personal", "sensible"},
             "origen_descripcion": {"especificacion", "generada_por_ia", "curada_manualmente"}}
    SNAKE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
    EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    PII = [("RUT", re.compile(r"\b\d{1,2}\.?\d{3}\.?\d{3}-[\dkK]\b")), ("correo", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"))]
    SENS = re.compile(r"(^|_)(rut|dv|run|nombre|nombres|apellido|apellidos|correo|email|telefono|direccion|nacimiento|genero|sexo)($|_)", re.I)
    TAGS_TABLA = ["dominio", "subdominio", "data_owner", "data_steward_producto", "data_steward_origen", "responsable_tecnico",
                  "clasificacion_producto", "origen_descripcion", "tarea_origen"]
    OBLIG_FICHA = ["descripcion", "objetivo", "granularidad"]
    cat, esq, obj = tabla.split(".")
    modo = "prod" if cat.endswith("_prod") else "dev"
    avisos, estado = [], "APLICADO"

    def q(s):
        return "'" + str(s).replace("\\", "\\\\").replace("'", "''") + "'"

    def hash_spec(s):
        return hashlib.sha256(json.dumps({"ficha": s["ficha"], "columnas": s["columnas"]}, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]

    def pii(texto):
        return [n for n, rx in PII if rx.search(texto or "")]

    # 1. Lectura de la tarea de ClickUp (egreso de red + token). Lector completo de la tarea: pendiente (ver diseno).
    egreso = "no probado"
    try:
        import urllib.request, urllib.error
        try:
            urllib.request.urlopen(urllib.request.Request("https://api.clickup.com/api/v2/user"), timeout=10)
            egreso = "200"
        except urllib.error.HTTPError as e:
            egreso = f"HTTP {e.code} (hay salida de red)"
    except Exception as e:
        egreso = f"SIN SALIDA: {type(e).__name__}"
    live, lectura, estado_tarea = None, "OK", ""
    try:
        token = dbutils.secrets.get(DOC_SECRET_SCOPE, DOC_SECRET_KEY).strip()   # el valor nunca se imprime; strip por si se guardó con salto de línea
        md_t, estado_tarea, miembros = leer_tarea(DOC_TASK_ID, token)
        live = parsear_spec(md_t, miembros, f"https://app.clickup.com/t/{DOC_TASK_ID}")
        if not live["columnas"] or not live["ficha"].get("descripcion"):
            live = None   # no degradar: una lectura parcial no se aplica
            raise ValueError("la tarea no sigue la plantilla (sin ficha o sin columnas)")
    except Exception as e:
        lectura = "SIN_LECTURA"
        avisos.append(("SIN_LECTURA", f"no se pudo leer ClickUp ({type(e).__name__}: {str(e)[:80]})"))

    # 2. Que spec se aplica
    h_aprob = hash_spec(SPEC_APROBADA)
    h_leida = hash_spec(live) if live else None
    if modo == "prod":
        spec = copy.deepcopy(SPEC_APROBADA)
        if live and h_leida != h_aprob:
            estado = "PENDIENTE_REAPROBACION"
            avisos.append(("PENDIENTE_REAPROBACION", "la tarea de ClickUp cambio despues de la aprobacion; se aplica la version aprobada"))
    else:
        spec = copy.deepcopy(live or SPEC_APROBADA)

    # 3. Validacion de la ficha (lo invalido no se aplica; lo faltante conserva el valor vigente)
    ficha = {}
    for k, v in spec["ficha"].items():
        v = (v or "").strip()
        if not v:
            continue
        if k in VOCAB and v not in VOCAB[k]:
            avisos.append(("BRECHA", f"ficha {k}='{v}' fuera del vocabulario: no se aplica")); continue
        if k in ("dominio", "subdominio") and not SNAKE.match(v):
            avisos.append(("BRECHA", f"ficha {k}='{v}' no esta en snake_case: no se aplica")); continue
        if k == "responsable_tecnico" and not EMAIL.match(v):
            avisos.append(("BRECHA", "ficha responsable_tecnico no es un correo: no se aplica")); continue
        if k in OBLIG_FICHA + ["detalle_fuentes"] and pii(v):
            avisos.append(("BRECHA", f"ficha {k} contiene {pii(v)}: no se aplica")); continue
        ficha[k] = v
    if not ficha.get("subdominio"):
        avisos.append(("BRECHA", "falta subdominio (aun no definido): no se aplica"))
    if estado_tarea and estado_tarea.strip().lower() not in DOC_ESTADOS_TAREA_OK:
        avisos.append(("ESTADO_TAREA", f"la tarea de ClickUp esta en '{estado_tarea}' (antes de 'doc'): se documenta igual y solo se avisa"))
    # 4. Estado actual del objeto. Se vuelve a leer despues de aplicar para comprobar de verdad (H2: nada capturado antes de aplicar).
    tabla_q = ".".join(f"`{p}`" for p in (cat, esq, obj))

    def leer_estado():
        reales_ = {r[0]: (r[1] or "") for r in spark.sql(
            f"SELECT column_name, comment FROM {cat}.information_schema.columns WHERE table_schema={q(esq)} AND table_name={q(obj)}").collect()}
        com_ = (spark.sql(f"SELECT comment FROM {cat}.information_schema.tables WHERE table_schema={q(esq)} AND table_name={q(obj)}").collect()[0][0] or "")
        tags_ = {r[0]: r[1] for r in spark.sql(
            f"SELECT tag_name, tag_value FROM {cat}.information_schema.table_tags WHERE schema_name={q(esq)} AND table_name={q(obj)}").collect()}
        ctags_ = {}
        for r in spark.sql(f"SELECT column_name, tag_name, tag_value FROM {cat}.information_schema.column_tags WHERE schema_name={q(esq)} AND table_name={q(obj)}").collect():
            ctags_.setdefault(r[0], {})[r[1]] = r[2]
        return reales_, com_, tags_, ctags_

    # H3: una clasificacion NO se puede bajar por una edicion de la tarea: la rebaja solo se aplica si la spec APROBADA (embebida en el VDP) ya trae el valor mas bajo.
    RANGO = {"clasificacion_producto": {"publico": 0, "interno": 1, "confidencial": 2}, "sensibilidad_dato": {"normal": 0, "personal": 1, "sensible": 2}}

    def es_rebaja(t, actual, nuevo, aprobado):
        r = RANGO.get(t)
        return bool(r) and actual in r and nuevo in r and r[nuevo] < r[actual] and aprobado != nuevo

    def rev_tags(prefijo, previos, tocados):
        # sentencias para volver atras: restaura los tags que existian y quita los que no existian
        poner = {t: previos[t] for t in tocados if previos.get(t) is not None}
        quitar = [t for t in tocados if previos.get(t) is None]
        out = []
        if poner:
            out.append(f"{prefijo} SET TAGS (" + ", ".join(f"{q(a)} = {q(b)}" for a, b in poner.items()) + ")")
        if quitar:
            out.append(f"{prefijo} UNSET TAGS (" + ", ".join(q(a) for a in quitar) + ")")
        return ";\n".join(out)

    def sentencias(est, rebajas=None):
        reales_, com_act, tags_act, ctags_ = est
        sent = []
        if all(ficha.get(k) for k in OBLIG_FICHA):
            nuevo = "\n".join([ficha["descripcion"], f"Objetivo: {ficha['objetivo']}", f"Granularidad: {ficha['granularidad']}"] +
                              ([f"Fuentes: {ficha['detalle_fuentes']}"] if ficha.get("detalle_fuentes") else []))
            if com_act.strip() != nuevo.strip():
                sent.append({"sql": f"COMMENT ON TABLE {tabla_q} IS {q(nuevo)}", "objeto": "TABLA", "columna": "", "elemento": "comment", "previo": com_act, "nuevo": nuevo,
                             "rollback": f"COMMENT ON TABLE {tabla_q} IS " + (q(com_act) if com_act else "NULL")})
        tt = {}
        for t in TAGS_TABLA:
            v = ficha.get(t)
            if not v or tags_act.get(t) == v:
                continue
            if es_rebaja(t, tags_act.get(t), v, (SPEC_APROBADA["ficha"].get(t) or "").strip()):
                if rebajas is not None:
                    rebajas.append(f"tabla: {t} '{tags_act.get(t)}' -> '{v}'")
                continue
            tt[t] = v
        if tt:
            sent.append({"sql": f"ALTER TABLE {tabla_q} SET TAGS (" + ", ".join(f"{q(t)} = {q(v)}" for t, v in tt.items()) + ")", "objeto": "TABLA", "columna": "", "elemento": "tags",
                         "previo": json.dumps({t: tags_act.get(t) for t in tt}, ensure_ascii=False), "nuevo": json.dumps(tt, ensure_ascii=False),
                         "rollback": rev_tags(f"ALTER TABLE {tabla_q}", tags_act, list(tt))})
        for c in sorted(reales_):
            d = spec["columnas"].get(c)
            if not d:
                continue
            desc = (d.get("descripcion") or "").strip()
            if desc and not pii(desc) and reales_[c].strip() != desc:
                sent.append({"sql": f"COMMENT ON COLUMN {tabla_q}.`{c}` IS {q(desc)}", "objeto": "COLUMNA", "columna": c, "elemento": "comment", "previo": reales_[c], "nuevo": desc,
                             "rollback": f"COMMENT ON COLUMN {tabla_q}.`{c}` IS " + (q(reales_[c]) if reales_[c] else "NULL")})
            tcol = {}
            for t in ("sensibilidad_dato", "origen_descripcion"):
                v = (d.get(t) or "").strip()
                actual = ctags_.get(c, {}).get(t)
                if not v or v not in VOCAB[t] or actual == v:
                    continue
                if es_rebaja(t, actual, v, ((SPEC_APROBADA["columnas"].get(c) or {}).get(t) or "").strip()):
                    if rebajas is not None:
                        rebajas.append(f"columna {c}: {t} '{actual}' -> '{v}'")
                    continue
                tcol[t] = v
            if tcol:
                pref = f"ALTER TABLE {tabla_q} ALTER COLUMN `{c}`"
                sent.append({"sql": f"{pref} SET TAGS (" + ", ".join(f"{q(a)} = {q(b)}" for a, b in tcol.items()) + ")", "objeto": "COLUMNA", "columna": c, "elemento": "tags",
                             "previo": json.dumps({t: ctags_.get(c, {}).get(t) for t in tcol}, ensure_ascii=False), "nuevo": json.dumps(tcol, ensure_ascii=False),
                             "rollback": rev_tags(pref, ctags_.get(c, {}), list(tcol))})
        return sent

    est0 = leer_estado()
    reales = est0[0]

    # 5. Brechas por columna (sin inventar valores)
    for c in sorted(reales):
        d = spec["columnas"].get(c)
        nivel = "CRITICO" if SENS.search(c) else "BRECHA"
        if not d:
            avisos.append((nivel if SENS.search(c) else "BRECHA", f"columna {c} sin definicion en la spec: conserva su valor vigente"))
            continue
        if not (d.get("descripcion") or "").strip():
            avisos.append(("BRECHA", f"columna {c} sin descripcion"))
        elif pii(d["descripcion"]):
            avisos.append(("BRECHA", f"columna {c}: la descripcion contiene {pii(d['descripcion'])}: no se aplica"))
        s = (d.get("sensibilidad_dato") or "").strip()
        if not s:
            avisos.append((nivel, f"columna {c} sin sensibilidad_dato: queda sin clasificar" + (" (nombre sensible)" if SENS.search(c) else "")))
        elif s not in VOCAB["sensibilidad_dato"]:
            avisos.append((nivel, f"columna {c}: sensibilidad_dato='{s}' fuera del vocabulario: no se aplica"))
    for c in spec["columnas"]:
        if c not in reales:
            avisos.append(("BRECHA", f"columna declarada {c} no existe en la tabla"))

    # 6. Aplicar sentencia por sentencia: un fallo no corta las demas y siempre queda registro (H9)
    rebajas = []
    sent = sentencias(est0, rebajas)
    for r in rebajas:
        avisos.append(("REBAJA_BLOQUEADA", f"{r}: no se baja la clasificacion sin aprobacion de Gobierno (spec aprobada); se conserva el valor vigente"))
    if not _doc_guardar_previo(tabla, sent):   # H5: se avisa pero no se detiene (decision del usuario: solo avisar)
        avisos.append(("BRECHA", "no se pudo guardar el valor previo: estos cambios no tienen respaldo para volver atras"))
    fallidas = 0
    for it in sent:
        try:
            spark.sql(it["sql"])
        except Exception as e:
            fallidas += 1
            avisos.append(("ERROR_SENTENCIA", f"{it['objeto'].lower()} {it['columna']} {it['elemento']}: {type(e).__name__}".replace("  ", " ")))
    # 7. Comprobacion real: releer el estado DESPUES de aplicar y recalcular (H2)
    pendientes = len(sentencias(leer_estado())) if sent else 0
    if pendientes:
        avisos.append(("VERIFICAR", f"tras aplicar quedan {pendientes} sentencia(s) pendientes: el estado real no coincide con la spec"))
    # 8. Estado final (H8): parcial > pendiente de reaprobacion (prod) > sin lectura > con brechas > aplicado
    if fallidas or pendientes:
        estado = "APLICADO_PARCIAL"
    elif estado == "APLICADO":
        if lectura == "SIN_LECTURA":
            estado = "APLICADO_SIN_LECTURA"
        elif any(a[0] in ("BRECHA", "CRITICO", "REBAJA_BLOQUEADA") for a in avisos):
            estado = "APLICADO_CON_BRECHAS"
    resumen = {"tabla": tabla, "modo": modo, "estado": estado, "lectura_clickup": lectura, "estado_tarea": estado_tarea, "egreso_clickup": egreso,
               "hash_aprobada": h_aprob, "hash_leida": h_leida, "sentencias": len(sent), "sentencias_fallidas": fallidas, "pendientes_tras_aplicar": pendientes,
               "bloque_version": DOC_BLOQUE_VERSION,
               "avisos_criticos": sum(1 for a in avisos if a[0] == "CRITICO"), "avisos_total": len(avisos)}
    _doc_registrar(tabla, modo, estado, lectura, egreso, h_aprob, h_leida, len(sent), avisos, estado_tarea, resumen["avisos_criticos"])
    print("[doc] " + json.dumps(resumen, ensure_ascii=False))
    for a, b in avisos:
        print(f"[doc][{a}] {b}")
    return resumen


def _doc_ejecutar(tabla):
    # La documentacion nunca deshace ni rompe la carga de datos, pero SIEMPRE deja registro
    try:
        return _doc_en_unity_catalog(tabla)
    except Exception as _e:
        print(f"[doc][ERROR] la documentacion fallo: {type(_e).__name__}: {str(_e)[:200]}")
        _doc_registrar(tabla, "prod" if tabla.split(".")[0].endswith("_prod") else "dev", "ERROR_DOC", "?", "?", None, None, 0,
                       [("ERROR", f"{type(_e).__name__}: {str(_e)[:120]}")])
        return None


# ---------------- Llamada a la documentacion ----------------
if ESCRIBIR and DOC_ACTIVA:
    _doc_resumen = _doc_ejecutar(table)
elif not ESCRIBIR:
    print("[doc] vista previa o DRY_RUN: no se documenta")

"""Prueba REAL del nodo de MERGE v3 en dev (serverless), con tablas de ensayo y los CINCO codigos de VDP. No toca tablas reales ni prod.

Escribe SOLO en gold_dev.security_prueba.tm_*_v3 y tm_*_v3b (las crea y las borra al final) y un notebook temporal en Drafts (se borra).
Lee gold_dev.academico.{patentes,sabaticos,acuerdos_transferencia,secretos_comerciales,spin_offs} como fuente (solo lectura).
Uso: python prueba_dev_v3.py --patentes P.json --sabaticos S.json --acuerdos A.json --secretos C.json --spinoffs O.json   (exports de los .designer.ipynb)
"""
import argparse, json, os, pathlib, subprocess, sys, tempfile, time, uuid

import parchar_nodo_merge as p

DB = r"C:\databricks_cli\databricks.exe"
ENV = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1", MSYS_NO_PATHCONV="1")
WH = "df8d6251c0eb71da"
NOMBRES = ["patentes", "sabaticos", "acuerdos", "secretos", "spinoffs"]


def cli(*args, body=None, check=True):
    cmd = [DB, *args, "-p", "DEFAULT"]
    if body is not None:
        tmp = pathlib.Path(tempfile.gettempdir()) / f"pmv3_{os.getpid()}.json"
        tmp.write_text(json.dumps(body), encoding="utf-8")
        cmd += ["--json", f"@{tmp}"]
    r = subprocess.run(cmd, capture_output=True, text=True, env=ENV, encoding="utf-8")
    if check and r.returncode:
        raise SystemExit("ERROR CLI: " + (r.stderr or r.stdout)[:500])
    return r.stdout


def codigo_base(ruta):
    nb = json.load(open(ruta, encoding="utf-8"))
    for c in nb["cells"]:
        src = "".join(c.get("source", []))
        if p.es_nodo_merge(src):
            nuevo = p.parchar_celda(src)
            h = nuevo.split('"""')[1]
            bloque = h.split("code: |")[1].split("\ninput:")[0].split("\ncheckpoint:")[0].lstrip("\n")
            return "\n".join(l[4:] if l.startswith("    ") else l.lstrip() for l in bloque.splitlines()) + "\n"
    raise SystemExit("no hay nodo de MERGE en " + ruta)


PLANTILLA = r'''# Databricks notebook source
import json, io, contextlib
from pyspark.sql import functions as F
from pyspark.sql.types import ArrayType

CODES = __CODES__
ESQ = "gold_dev.security_prueba"
VDP = {"patentes": "gold_dev.academico.patentes", "sabaticos": "gold_dev.academico.sabaticos", "acuerdos": "gold_dev.academico.acuerdos_transferencia",
       "secretos": "gold_dev.academico.secretos_comerciales", "spinoffs": "gold_dev.academico.spin_offs"}
EXTRAS = {"patentes": 245, "sabaticos": 2, "acuerdos": 126, "secretos": 108, "spinoffs": 130}   # como en gold_prod
MAPPING = {"patentes": None, "sabaticos": "id", "acuerdos": "id", "secretos": "id", "spinoffs": "id"}   # como en gold_prod
RES = []
CREADAS = []


def chk(caso, cond, detalle=""):
    RES.append({"caso": caso, "ok": bool(cond), "detalle": str(detalle)[:260]})


def correr(nombre, tabla, df, dry=False, drop=False, activar=False, lista=()):
    c = CODES[nombre].replace('table = "%s"' % VDP[nombre], 'table = "%s"' % tabla)
    c = c.replace("DRY_RUN = False   #", "DRY_RUN = %s   #" % dry, 1).replace("DROP_EXTRA = False   #", "DROP_EXTRA = %s   #" % drop, 1)
    c = c.replace("ACTIVAR_COLUMN_MAPPING = False   #", "ACTIVAR_COLUMN_MAPPING = %s   #" % activar, 1).replace("COLUMNAS_A_ELIMINAR = []   #", "COLUMNAS_A_ELIMINAR = %r   #" % (list(lista),), 1)
    buf = io.StringIO()
    exc = None
    with contextlib.redirect_stdout(buf):
        try:
            exec(c, {"spark": spark, "inputs": {"data": [df]}, "dbutils": dbutils})
        except Exception as e:
            exc = e
    return buf.getvalue(), exc


def cols(t):
    return [f.name for f in spark.table(t).schema.fields]


def hash_tabla(t, columnas):
    return spark.table(t).select(F.sum(F.xxhash64(*[F.col(c) for c in columnas]).cast("decimal(38,0)")).alias("h")).collect()[0]["h"]


def ultimo_merge(t):
    for r in spark.sql("DESCRIBE HISTORY %s" % t).orderBy(F.desc("version")).collect():
        if r["operation"] == "MERGE":
            m = r["operationMetrics"]
            return {"upd": int(m.get("numTargetRowsUpdated", 0)), "ins": int(m.get("numTargetRowsInserted", 0)), "del": int(m.get("numTargetRowsDeleted", 0))}
    return None


def n_ops(t, op):
    return spark.sql("DESCRIBE HISTORY %s" % t).filter(F.col("operation") == op).count()


def version(t):
    return spark.sql("DESCRIBE HISTORY %s" % t).agg(F.max("version")).collect()[0][0]


def mapeo(t):
    return {r[0]: r[1] for r in spark.sql("SHOW TBLPROPERTIES %s" % t).collect()}.get("delta.columnMapping.mode")


def fuente(nombre):
    d = spark.table(VDP[nombre])
    if nombre == "secretos":  # sus fechas van en COLUMNAS_GOLD y el VDP las entrega en NULL (nodo prepare_5)
        return d.withColumn("fecha_creacion", F.lit(None).cast("timestamp")).withColumn("fecha_actualizacion", F.lit(None).cast("timestamp"))
    return d.drop("fecha_creacion", "fecha_actualizacion")


def crear(nombre, t, n_extra, mapping):
    # n_extra columnas sobrantes: texto, enteros, fechas y un arreglo (como las de prod)
    k = max(n_extra - 5, 0)
    partes = ["CAST(1 AS STRING) AS x_%03d" % i for i in range(1, k + 1)]
    if n_extra > 5:
        partes += ["CAST(%d AS INT) AS xi_%02d" % (i, i) for i in range(1, 3)] + ["current_date() AS xd_%02d" % i for i in range(1, 3)] + ["array('a','b') AS xa_01"]
    else:
        partes = ["CAST(1 AS STRING) AS x_%03d" % i for i in range(1, n_extra + 1)]
    prop = ""
    if mapping:
        prop = "TBLPROPERTIES ('delta.columnMapping.mode'='%s','delta.minReaderVersion'='2','delta.minWriterVersion'='5')" % mapping
    spark.sql("CREATE OR REPLACE TABLE %s %s AS SELECT *, %s FROM %s" % (t, prop, ", ".join(partes), VDP[nombre]))
    CREADAS.append(t)


try:
    # ============ PARTE 1: Patentes (sin column mapping, 245 sobrantes): comportamiento detallado ============
    N = "patentes"
    T1 = ESQ + ".tm_patentes_v3"
    FUENTE = VDP[N]
    df = spark.table(FUENTE).drop("fecha_creacion", "fecha_actualizacion")
    n_fuente = df.count()
    crear(N, T1, EXTRAS[N], MAPPING[N])
    todas = cols(T1)
    permitidas = [c for c in todas if not c.startswith(("x_", "xi_", "xd_", "xa_"))]
    extras = [c for c in todas if c not in permitidas]
    chk("P0 base: la tabla de ensayo tiene %d sobrantes y las mismas filas que la fuente" % EXTRAS[N], len(extras) == EXTRAS[N] and spark.table(T1).count() == n_fuente, "%d columnas, %d sobrantes" % (len(todas), len(extras)))
    h0 = hash_tabla(T1, permitidas)

    out, exc = correr(N, T1, df)
    chk("P1 version base (parametros por defecto): con %d sobrantes NO elimina nada y avisa" % EXTRAS[N], exc is None and len(cols(T1)) == len(todas) and "NO estan aprobadas" in out and n_ops(T1, "DROP COLUMNS") == 0 and hash_tabla(T1, permitidas) == h0, (str(exc) if exc else "") + out[-160:])
    out, exc = correr(N, T1, df, drop=False, lista=extras)
    chk("P2 lista aprobada pero DROP_EXTRA=False: no elimina (la limpieza es explicita)", exc is None and len(cols(T1)) == len(todas) and "DROP_EXTRA=False" in out, (str(exc) if exc else ""))
    v1 = version(T1)
    out, exc = correr(N, T1, df, dry=True, drop=True, activar=True, lista=extras)
    chk("P3 DRY_RUN con limpieza: no cambia nada (esquema, version)", exc is None and len(cols(T1)) == len(todas) and version(T1) == v1 and "DRY_RUN" in out, (str(exc) if exc else "") + out[-120:])
    out, exc = correr(N, T1, df, drop=True, activar=False, lista=extras)
    chk("P4 tabla sin column mapping y ACTIVAR_COLUMN_MAPPING=False: falla antes de escribir y no cambia nada", exc is not None and "ACTIVAR_COLUMN_MAPPING" in str(exc) and len(cols(T1)) == len(todas) and mapeo(T1) is None, str(exc)[:140])
    out, exc = correr(N, T1, df, drop=True, activar=True, lista=extras + ["huella_registro"])
    chk("P5 lista con una columna del contrato: falla antes de escribir", exc is not None and "contrato" in str(exc) and len(cols(T1)) == len(todas), str(exc)[:140])

    spark.sql("ALTER TABLE %s ADD COLUMNS (zz_no_aprobada STRING)" % T1)
    ops0 = n_ops(T1, "DROP COLUMNS")
    out, exc = correr(N, T1, df, drop=True, activar=True, lista=extras + ["no_existe_nunca"])
    c3 = cols(T1)
    chk("P6 limpieza real: activa column mapping, elimina las %d aprobadas con UN solo ALTER, ignora un nombre inexistente y deja la no aprobada" % EXTRAS[N],
        exc is None and sorted(c3) == sorted(permitidas + ["zz_no_aprobada"]) and mapeo(T1) == "name" and n_ops(T1, "DROP COLUMNS") - ops0 == 1 and "Eliminadas %d" % EXTRAS[N] in out,
        (str(exc) if exc else "") + "%d columnas; mapping=%s; ops DROP=%d" % (len(c3), mapeo(T1), n_ops(T1, "DROP COLUMNS") - ops0))
    chk("P7 limpieza real: mismas filas y datos conservados idénticos (sin actualizaciones espurias)", spark.table(T1).count() == n_fuente and hash_tabla(T1, permitidas) == h0, "filas %d de %d" % (spark.table(T1).count(), n_fuente))
    out, exc = correr(N, T1, df, drop=True, activar=True, lista=extras)
    m = ultimo_merge(T1)
    chk("P8 idempotente: segunda corrida sin cambios ni nuevo DROP", exc is None and m and m["upd"] == 0 and m["ins"] == 0 and m["del"] == 0 and n_ops(T1, "DROP COLUMNS") - ops0 == 1 and "zz_no_aprobada" in cols(T1), str(m))

    esperadas = df.filter(F.col("unidad_academica").isNotNull() | F.col("unidades_academicas_secundarias").isNotNull()).count()
    spark.sql("UPDATE %s SET unidad_academica = NULL, unidades_academicas_secundarias = NULL" % T1)
    out, exc = correr(N, T1, df)
    m = ultimo_merge(T1)
    dif = spark.table(T1).select("id_patente", "rut_academico", "unidad_academica").join(df.select("id_patente", "rut_academico", F.col("unidad_academica").alias("u")), ["id_patente", "rut_academico"]).filter(~F.col("unidad_academica").eqNullSafe(F.col("u"))).count()
    chk("P9 columnas fuera de la huella vacías: el MERGE las rellena (los %d registros)" % esperadas, exc is None and m and m["upd"] == esperadas and dif == 0, "actualizadas %s; diferencias restantes %d" % (m, dif))

    ids = [r[0] for r in df.select("id_patente").orderBy("id_patente").limit(5).collect()]
    n_esp = df.filter(F.col("id_patente").isin(ids)).count()
    df6 = df.withColumn("titulo_solicitud", F.when(F.col("id_patente").isin(ids), F.concat(F.col("titulo_solicitud"), F.lit(" [x]"))).otherwise(F.col("titulo_solicitud")))
    out, exc = correr(N, T1, df6)
    m = ultimo_merge(T1)
    chk("P10 un campo cambia sin cambiar la huella: se actualizan solo las %d filas de esos 5 ids" % n_esp, exc is None and m and m["upd"] == n_esp, "esperadas %d; %s" % (n_esp, m))
    out, exc = correr(N, T1, df)
    chk("P11 se restauran esas filas", exc is None and spark.table(T1).filter(F.col("titulo_solicitud").endswith(" [x]")).count() == 0, "")

    id0 = ids[0]
    spark.sql("UPDATE %s SET unidades_academicas_secundarias = array('zz','aa') WHERE id_patente = %s" % (T1, repr(id0) if isinstance(id0, str) else id0))
    df7 = df.withColumn("unidades_academicas_secundarias", F.when(F.col("id_patente") == id0, F.array(F.lit("aa"), F.lit("zz"))).otherwise(F.col("unidades_academicas_secundarias")))
    out, exc = correr(N, T1, df7)
    m = ultimo_merge(T1)
    chk("P12 arreglo con otro orden y mismos elementos: NO se actualiza", exc is None and m and m["upd"] == 0, str(m))
    out, exc = correr(N, T1, df)
    m = ultimo_merge(T1)
    chk("P13 arreglo con elementos distintos: SÍ se actualiza (1 fila)", exc is None and m and m["upd"] == 1, str(m))

    out, exc = correr(N, T1, df.filter(~F.col("id_patente").isin(ids[:2])))
    m1 = ultimo_merge(T1)
    out, exc2 = correr(N, T1, df)
    m2 = ultimo_merge(T1)
    chk("P14 filas que salen de la fuente se borran y al volver se insertan", exc is None and exc2 is None and m1["del"] > 0 and m2["ins"] == m1["del"] and spark.table(T1).count() == n_fuente, "%s %s" % (m1, m2))
    out, exc = correr(N, T1, df.drop("unidad_academica"))
    chk("P15 falta una columna esperada en la entrada: el nodo falla (guardia existente)", exc is not None and "ya no entrega columnas" in str(exc), str(exc)[:100])
    out, exc = correr(N, T1, df.unionByName(df.limit(1)))
    chk("P16 llaves duplicadas en la entrada: el nodo falla (guardia existente)", exc is not None and "Llaves duplicadas" in str(exc), str(exc)[:100])

    # ============ PARTE 2: los cinco VDP con su propio codigo y los datos de su tabla ============
    for N in ("sabaticos", "acuerdos", "secretos", "spinoffs", "patentes"):
        T = ESQ + ".tm_" + N + "_v3b"
        FU = VDP[N]
        dfn = fuente(N)
        nf = dfn.count()
        crear(N, T, EXTRAS[N], MAPPING[N])
        tod = cols(T)
        perm = [c for c in tod if not c.startswith(("x_", "xi_", "xd_", "xa_"))]
        ext = [c for c in tod if c not in perm]
        h = hash_tabla(T, perm)
        out, exc = correr(N, T, dfn)
        chk("%s-1 version base: no elimina nada (%d sobrantes)" % (N, len(ext)), exc is None and len(cols(T)) == len(tod) and hash_tabla(T, perm) == h, (str(exc) if exc else ""))
        ops = n_ops(T, "DROP COLUMNS")
        out, exc = correr(N, T, dfn, drop=True, activar=True, lista=ext)
        chk("%s-2 limpieza: elimina las %d aprobadas con un solo ALTER, deja las columnas del contrato, mismas filas y datos" % (N, len(ext)),
            exc is None and sorted(cols(T)) == sorted(perm) and spark.table(T).count() == nf and hash_tabla(T, perm) == h and n_ops(T, "DROP COLUMNS") - ops == 1 and mapeo(T) in ("name", "id"), (str(exc) if exc else "") + "%d columnas" % len(cols(T)))
        out, exc = correr(N, T, dfn, drop=True, activar=True, lista=ext)
        m = ultimo_merge(T)
        chk("%s-3 idempotente: sin cambios y sin nuevo DROP" % N, exc is None and m and m["upd"] == 0 and m["ins"] == 0 and m["del"] == 0 and n_ops(T, "DROP COLUMNS") - ops == 1, str(m))
        arr = [f.name for f in dfn.schema.fields if isinstance(f.dataType, ArrayType)]
        if arr:
            dfa = dfn
            for a in arr:
                dfa = dfa.withColumn(a, F.reverse(F.col(a)))
            out, exc = correr(N, T, dfa)
            m = ultimo_merge(T)
            chk("%s-4 arreglos en otro orden (%d columnas de arreglo): no se actualiza ninguna fila" % (N, len(arr)), exc is None and m and m["upd"] == 0, str(m))
        else:
            chk("%s-4 sin columnas de arreglo: no aplica" % N, True, "")
finally:
    for t in CREADAS:
        try:
            spark.sql("DROP TABLE IF EXISTS %s" % t)
        except Exception as e:
            RES.append({"caso": "LIMPIEZA " + t, "ok": False, "detalle": str(e)[:150]})

dbutils.notebook.exit(json.dumps(RES))
'''


def main():
    ap = argparse.ArgumentParser()
    for n in NOMBRES:
        ap.add_argument("--" + n, required=True)
    ap.add_argument("--drafts", default="/Workspace/Users/victor.araneda@uc.cl/Drafts")
    a = ap.parse_args()
    codes = {n: codigo_base(getattr(a, n)) for n in NOMBRES}
    nb = PLANTILLA.replace("__CODES__", repr(codes))
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp / "nb.py").write_text(nb, encoding="utf-8")
    draft = f"{a.drafts}/test_nodo_merge_v3_{uuid.uuid4().hex[:6]}"
    cli("workspace", "import", draft, "--file", str(tmp / "nb.py"), "--language", "PYTHON", "--format", "SOURCE", "--overwrite")
    resultado = None
    try:
        rid = json.loads(cli("jobs", "submit", "--no-wait", "--output", "json", body={"run_name": "prueba nodo merge v3 (dev, tablas de ensayo)", "tasks": [
            {"task_key": "t", "notebook_task": {"notebook_path": draft, "source": "WORKSPACE"}}]}))["run_id"]
        print("job lanzado, run_id", rid)
        t0 = time.time()
        while time.time() - t0 < 2400:
            s = json.loads(cli("jobs", "get-run", str(rid), "--output", "json"))
            if s["state"].get("life_cycle_state") in ("TERMINATED", "INTERNAL_ERROR", "SKIPPED"):
                break
            time.sleep(20)
        print("estado:", s["state"].get("life_cycle_state"), s["state"].get("result_state"), f"({int(time.time()-t0)} s)")
        o = json.loads(cli("jobs", "get-run-output", str(s["tasks"][0]["run_id"]), "--output", "json", check=False) or "{}")
        if o.get("error"):
            print("ERROR del job:", o["error"][:800], "\n", (o.get("error_trace") or "")[-800:])
        if o.get("notebook_output", {}).get("result"):
            resultado = json.loads(o["notebook_output"]["result"])
    finally:
        try:
            cli("workspace", "delete", draft)
        except SystemExit as e:
            print("AVISO: no se pudo borrar el notebook temporal:", e)
        for n in NOMBRES:
            for suf in ("_v3", "_v3b"):
                cli("api", "post", "/api/2.0/sql/statements", body={"warehouse_id": WH, "statement": f"DROP TABLE IF EXISTS gold_dev.security_prueba.tm_{n}{suf}", "wait_timeout": "30s"}, check=False)
    if resultado is None:
        sys.exit("sin resultado")
    ok = sum(1 for r in resultado if r["ok"])
    for r in resultado:
        print(("  OK    " if r["ok"] else "  FALLA ") + r["caso"] + ("" if r["ok"] else "  -> " + r["detalle"]))
    print(f"\nRESULTADO: {ok} de {len(resultado)} casos OK")
    json.dump(resultado, open(pathlib.Path(__file__).with_name("resultado_prueba_dev.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

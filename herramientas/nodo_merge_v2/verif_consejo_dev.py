"""Verifica en dev, con tablas de ensayo, afirmaciones del consejo sobre DROP COLUMNS (2026-12-01).
Escribe SOLO en gold_dev.security_prueba.tm_verif_a / tm_verif_b / tm_verif_c (las borra al final) y un notebook temporal en Drafts (se borra).
Preguntas: (1) ¿tras DROP COLUMNS los datos siguen visibles por viaje en el tiempo? (2) ¿el historial registra los nombres eliminados? (3) ¿RESTORE devuelve las columnas?
(4) ¿REORG ... APPLY (PURGE) + VACUUM los borran? (5) ¿los lotes de DROP son atómicos? ¿y un solo ALTER? (6) ¿un solo ALTER con 245 columnas funciona?"""
import json, os, pathlib, subprocess, sys, tempfile, time, uuid

DB = r"C:\databricks_cli\databricks.exe"
ENV = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1", MSYS_NO_PATHCONV="1")
WH = "df8d6251c0eb71da"
TABLAS = ["gold_dev.security_prueba.tm_verif_a", "gold_dev.security_prueba.tm_verif_b", "gold_dev.security_prueba.tm_verif_c"]

NB = r'''# Databricks notebook source
import json
from pyspark.sql import functions as F
ESQ = "gold_dev.security_prueba"
A, B, C = ESQ + ".tm_verif_a", ESQ + ".tm_verif_b", ESQ + ".tm_verif_c"
R = {}


def intenta(f):
    try:
        return ("OK", f())
    except Exception as e:
        return ("ERROR", str(e).split("\n")[0][:220])


try:
    # ---- A: 245 columnas pii_ con datos, mapping name
    cols = ", ".join("concat('dato_', CAST(id AS STRING)) AS pii_%03d" % i for i in range(1, 246))
    spark.sql("CREATE OR REPLACE TABLE %s TBLPROPERTIES ('delta.columnMapping.mode'='name','delta.minReaderVersion'='2','delta.minWriterVersion'='5') AS SELECT id, %s FROM (SELECT explode(sequence(1,3)) AS id)" % (A, cols))
    v1 = spark.sql("DESCRIBE HISTORY %s" % A).agg(F.max("version")).collect()[0][0]
    nombres = ", ".join("`pii_%03d`" % i for i in range(1, 246))
    R["6_un_solo_ALTER_con_245_columnas"] = intenta(lambda: spark.sql("ALTER TABLE %s DROP COLUMNS (%s)" % (A, nombres)))
    R["6b_columnas_que_quedan"] = len(spark.table(A).columns)
    R["1_viaje_en_el_tiempo_muestra_datos_borrados"] = intenta(lambda: spark.sql("SELECT count(pii_001) AS n FROM %s VERSION AS OF %d" % (A, v1)).collect()[0]["n"])
    h = spark.sql("DESCRIBE HISTORY %s" % A).orderBy(F.desc("version")).first()
    R["2_historial_operacion"] = h["operation"]
    R["2b_historial_registra_nombres"] = "pii_001" in str(h["operationParameters"]) and "pii_245" in str(h["operationParameters"])
    R["3_RESTORE_a_la_version_previa"] = intenta(lambda: spark.sql("RESTORE TABLE %s TO VERSION AS OF %d" % (A, v1)).collect()[0].asDict())
    R["3b_columnas_tras_RESTORE"] = len(spark.table(A).columns)
    # volver a eliminar si el RESTORE las devolvió
    if len(spark.table(A).columns) > 1:
        spark.sql("ALTER TABLE %s DROP COLUMNS (%s)" % (A, nombres))
    v_drop = spark.sql("DESCRIBE HISTORY %s" % A).agg(F.max("version")).collect()[0][0]
    R["4_REORG_PURGE"] = intenta(lambda: spark.sql("REORG TABLE %s APPLY (PURGE)" % A).collect())
    spark.sql("ALTER TABLE %s SET TBLPROPERTIES ('delta.deletedFileRetentionDuration'='interval 0 hours','delta.logRetentionDuration'='interval 0 hours')" % A)
    try:
        spark.conf.set("spark.databricks.delta.retentionDurationCheck.enabled", "false")
    except Exception as e:
        R["4c_no_se_pudo_desactivar_el_chequeo_de_retencion"] = str(e)[:150]
    R["4b_VACUUM_0_horas"] = intenta(lambda: spark.sql("VACUUM %s RETAIN 0 HOURS" % A).collect()[0].asDict() if False else spark.sql("VACUUM %s RETAIN 0 HOURS" % A).count())
    R["4d_viaje_en_el_tiempo_tras_purge_y_vacuum"] = intenta(lambda: spark.sql("SELECT count(pii_001) AS n FROM %s VERSION AS OF %d" % (A, v1)).collect()[0]["n"])

    # ---- B: borrado en lotes; el 2.º lote falla (columna inexistente)
    cols = ", ".join("CAST(id AS STRING) AS c_%03d" % i for i in range(1, 101))
    spark.sql("CREATE OR REPLACE TABLE %s TBLPROPERTIES ('delta.columnMapping.mode'='name','delta.minReaderVersion'='2','delta.minWriterVersion'='5') AS SELECT id, %s FROM (SELECT explode(sequence(1,3)) AS id)" % (B, cols))
    n0 = len(spark.table(B).columns)
    lote1 = ", ".join("`c_%03d`" % i for i in range(1, 51))
    lote2 = ", ".join(["`c_%03d`" % i for i in range(51, 100)] + ["`no_existe`"])
    spark.sql("ALTER TABLE %s DROP COLUMNS (%s)" % (B, lote1))
    r2 = intenta(lambda: spark.sql("ALTER TABLE %s DROP COLUMNS (%s)" % (B, lote2)))
    R["5_lotes_de_50_si_falla_el_2do"] = {"resultado_2do_lote": r2[0], "columnas_antes": n0, "columnas_despues": len(spark.table(B).columns)}

    # ---- C: un solo ALTER con una columna inexistente: ¿atómico?
    spark.sql("CREATE OR REPLACE TABLE %s TBLPROPERTIES ('delta.columnMapping.mode'='name','delta.minReaderVersion'='2','delta.minWriterVersion'='5') AS SELECT id, %s FROM (SELECT explode(sequence(1,3)) AS id)" % (C, cols))
    n0c = len(spark.table(C).columns)
    todas = ", ".join(["`c_%03d`" % i for i in range(1, 100)] + ["`no_existe`"])
    rc = intenta(lambda: spark.sql("ALTER TABLE %s DROP COLUMNS (%s)" % (C, todas)))
    R["5b_un_solo_ALTER_si_una_columna_no_existe"] = {"resultado": rc[0], "columnas_antes": n0c, "columnas_despues": len(spark.table(C).columns)}
finally:
    for t in (A, B, C):
        try:
            spark.sql("DROP TABLE IF EXISTS %s" % t)
        except Exception as e:
            R["LIMPIEZA_" + t] = str(e)[:100]
dbutils.notebook.exit(json.dumps(R, default=str))
'''


def cli(*args, body=None, check=True):
    cmd = [DB, *args, "-p", "DEFAULT"]
    if body is not None:
        tmp = pathlib.Path(tempfile.gettempdir()) / f"vc_{os.getpid()}.json"
        tmp.write_text(json.dumps(body), encoding="utf-8")
        cmd += ["--json", f"@{tmp}"]
    r = subprocess.run(cmd, capture_output=True, text=True, env=ENV, encoding="utf-8")
    if check and r.returncode:
        raise SystemExit("ERROR CLI: " + (r.stderr or r.stdout)[:500])
    return r.stdout


def main():
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp / "nb.py").write_text(NB, encoding="utf-8")
    draft = f"/Workspace/Users/victor.araneda@uc.cl/Drafts/verif_consejo_{uuid.uuid4().hex[:6]}"
    cli("workspace", "import", draft, "--file", str(tmp / "nb.py"), "--language", "PYTHON", "--format", "SOURCE", "--overwrite")
    res = None
    try:
        rid = json.loads(cli("jobs", "submit", "--no-wait", "--output", "json", body={"run_name": "verificacion consejo DROP COLUMNS (dev)", "tasks": [
            {"task_key": "t", "notebook_task": {"notebook_path": draft, "source": "WORKSPACE"}}]}))["run_id"]
        t0 = time.time()
        while time.time() - t0 < 1500:
            s = json.loads(cli("jobs", "get-run", str(rid), "--output", "json"))
            if s["state"].get("life_cycle_state") in ("TERMINATED", "INTERNAL_ERROR", "SKIPPED"):
                break
            time.sleep(15)
        print("estado:", s["state"].get("life_cycle_state"), s["state"].get("result_state"))
        o = json.loads(cli("jobs", "get-run-output", str(s["tasks"][0]["run_id"]), "--output", "json", check=False) or "{}")
        if o.get("error"):
            print("ERROR:", o["error"][:600])
        if o.get("notebook_output", {}).get("result"):
            res = json.loads(o["notebook_output"]["result"])
    finally:
        try:
            cli("workspace", "delete", draft)
        except SystemExit as e:
            print("AVISO borrar notebook:", e)
        for t in TABLAS:
            cli("api", "post", "/api/2.0/sql/statements", body={"warehouse_id": WH, "statement": f"DROP TABLE IF EXISTS {t}", "wait_timeout": "30s"}, check=False)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    if res:
        json.dump(res, open(pathlib.Path(__file__).with_name("resultado_verif_consejo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

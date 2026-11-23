"""Renombra columnas de salida en un VDP (Lakeflow Designer), lo re-ejecuta y valida la tabla con una huella de contenido.

SOLO escribe en gold_dev (carpeta Build del workspace y la tabla del VDP). Cada fase imprime lo que hace.

Uso (siempre empezar con --dry, que solo lee y cuenta):
  # editar el alias de una o varias columnas
  python -I renombrar_columna_vdp.py --vdp "Build/Planes de Estudios - VDP" --tabla gold_dev.estudiante.planes_estudios \
      --par "length(spriden.spriden_id)-1) as rut,=>length(spriden.spriden_id)-1) as rut_estudiante," \
      --cols rut:rut_estudiante --respaldos <carpeta> [--esperadas 2] [--dry]
  # el notebook ya está corregido y solo hay que re-ejecutarlo (no edita nada)
  python -I renombrar_columna_vdp.py --vdp "Build/Planes Periodicos - VDP" --tabla gold_dev.estudiante.planes_periodicos \
      --sin-editar --cols rut:rut_estudiante --respaldos <carpeta>

Parámetros:
  --par "VIEJO=>NUEVO"   (repetible) cadena exacta a reemplazar. Cada una debe aparecer --esperadas veces (2: cabecera y código generado).
  --cols viejo:nuevo,... columnas de la tabla que cambian de nombre (para validar el esquema y la huella).
  --sin-editar           no modifica el notebook: comprueba que los nombres nuevos ya figuran en él y lo re-ejecuta.
Fases: 1) respaldo y conteo de ocurrencias (se detiene si no coinciden); 2) huella previa (filas, hash de contenido, RUT distintos);
3) edición e importación conservando DESIGNER_FILE; 4) ejecución puntual serverless; 5) validación: esquema esperado y huella igual
(si difiere, compara con la versión previa por viaje en el tiempo solo si sigue disponible, retención de 168 h).
"""
import argparse, json, os, pathlib, re, subprocess, sys, tempfile, time

DB = r"C:\databricks_cli\databricks.exe"
WH = "df8d6251c0eb71da"
ENTORNO = dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1")
AUDITORIA = {"fecha_ultima_ejecucion", "ultima_ejecucion", "fecha_ultima_actualizacion"}  # cambian en cada corrida (getdate())


def cli(*args, body=None, check=True):
    cmd = [DB, *args, "-p", "DEFAULT"]
    if body is not None:
        tmp = pathlib.Path(tempfile.gettempdir()) / f"rcv_{os.getpid()}.json"
        tmp.write_text(json.dumps(body), encoding="utf-8")
        cmd += ["--json", f"@{tmp}"]
    r = subprocess.run(cmd, capture_output=True, text=True, env=ENTORNO, encoding="utf-8")
    if check and r.returncode != 0:
        raise SystemExit("ERROR CLI: " + (r.stderr or r.stdout)[:500])
    return r


def sql(statement):
    d = json.loads(cli("api", "post", "/api/2.0/sql/statements",
                       body={"warehouse_id": WH, "statement": statement, "wait_timeout": "10s", "format": "JSON_ARRAY"}).stdout)
    while d["status"]["state"] in ("PENDING", "RUNNING"):
        time.sleep(3)
        d = json.loads(cli("api", "get", f"/api/2.0/sql/statements/{d['statement_id']}").stdout)
    if d["status"]["state"] != "SUCCEEDED":
        raise SystemExit("FALLÓ SQL: " + json.dumps(d["status"])[:600])
    return [c["name"] for c in d["manifest"]["schema"]["columns"]], d.get("result", {}).get("data_array", [])


def texto_celdas(ruta):
    d = json.load(open(ruta, encoding="utf-8"))
    return d, ["".join(c["source"]) if isinstance(c["source"], list) else c["source"] for c in d["cells"]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vdp", required=True); ap.add_argument("--tabla", required=True)
    ap.add_argument("--par", action="append", default=[]); ap.add_argument("--cols", required=True)
    ap.add_argument("--esperadas", type=int, default=2); ap.add_argument("--respaldos", required=True)
    ap.add_argument("--sin-editar", action="store_true"); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    if not a.tabla.startswith("gold_dev."):
        raise SystemExit("Solo se permite escribir en gold_dev.")
    mapa = dict(p.split(":") for p in a.cols.split(","))            # viejo -> nuevo
    pares = [tuple(p.split("=>", 1)) for p in a.par]
    if not a.sin_editar and not pares:
        raise SystemExit("Falta --par (o usar --sin-editar).")
    ruta_ws = f"/Workspace/Productos_de_datos/{a.vdp}.designer.ipynb"
    carpeta = pathlib.Path(a.respaldos); carpeta.mkdir(parents=True, exist_ok=True)
    nombre = re.sub(r"[^\w.-]+", "_", a.vdp)
    resp = carpeta / f"{nombre}.original.ipynb"

    # --- Fase 1 ---
    cli("workspace", "export", ruta_ws, "--file", str(resp))
    d, celdas = texto_celdas(resp)
    print(f"[1] {a.vdp}: {len(celdas)} celdas; respaldo: {resp}")
    if a.sin_editar:
        for nueva in mapa.values():
            n = sum(c.count(nueva) for c in celdas)
            print(f"    '{nueva}' figura {n} veces en el notebook")
            if n == 0:
                raise SystemExit("ALTO: el notebook no menciona el nombre nuevo; no es seguro re-ejecutarlo sin editar.")
    else:
        for viejo, nuevo in pares:
            n = sum(c.count(viejo) for c in celdas)
            print(f"    ocurrencias de {viejo!r}: {n} (esperadas {a.esperadas})")
            if n != a.esperadas:
                raise SystemExit("ALTO: el número de ocurrencias no coincide; no se toca nada.")
    # --- Fase 2 ---
    _, h = sql(f"SELECT max(version) FROM (DESCRIBE HISTORY {a.tabla})")
    ver = int(h[0][0])
    cols_prev0, _ = sql(f"SELECT * FROM {a.tabla} LIMIT 0")
    com_prev = [c for c in cols_prev0 if c.lower() not in AUDITORIA]
    huella = lambda cs: "sum(CAST(xxhash64(" + ", ".join(f"CAST({c} AS STRING)" for c in cs) + ") AS DECIMAL(38,0)))"
    _, fp0 = sql(f"SELECT count(*), {huella(com_prev)}, count(DISTINCT {next(iter(mapa))}) FROM {a.tabla}")
    print(f"[2] {a.tabla}: versión Delta previa = {ver}; huella previa (filas, hash, RUT distintos): {fp0[0]}")
    if a.dry:
        print("(--dry: no se modificó nada)"); return

    # --- Fase 3 ---
    if not a.sin_editar:
        for c in d["cells"]:
            src = c["source"]
            for viejo, nuevo in pares:
                src = [p.replace(viejo, nuevo) for p in src] if isinstance(src, list) else src.replace(viejo, nuevo)
            c["source"] = src
        parchado = carpeta / f"{nombre}.parchado.ipynb"
        json.dump(d, open(parchado, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        cli("workspace", "import", ruta_ws, "--file", str(parchado), "--format", "JUPYTER", "--overwrite")
        tipo = json.loads(cli("workspace", "get-status", ruta_ws, "--output", "json").stdout)["object_type"]
        post = carpeta / f"{nombre}.post.ipynb"
        cli("workspace", "export", ruta_ws, "--file", str(post))
        _, celdas2 = texto_celdas(post)
        # si la cadena vieja es prefijo de la nueva, sus apariciones dentro de la nueva no cuentan como restantes
        quedan = sum(c.count(v) - (c.count(n) if v in n else 0) for c in celdas2 for v, n in pares); nuevas = sum(c.count(n) for c in celdas2 for _, n in pares)
        print(f"[3] importado; tipo = {tipo}; cadenas viejas restantes = {quedan}; cadenas nuevas presentes = {nuevas}")
        if tipo != "DESIGNER_FILE" or quedan != 0 or nuevas < a.esperadas * len(pares):
            raise SystemExit("ALTO: la verificación posterior a la importación falló. Respaldo en " + str(resp))
    else:
        print("[3] --sin-editar: el notebook no se modifica")

    # --- Fase 4 ---
    ruta_job = f"/Productos_de_datos/{a.vdp}.designer.ipynb"
    run = json.loads(cli("jobs", "submit", "--no-wait", "--output", "json", body={
        "run_name": f"RUT: {a.vdp}", "tasks": [{"task_key": "vdp", "notebook_task": {"notebook_path": ruta_job, "source": "WORKSPACE"}}]}).stdout)["run_id"]
    print(f"[4] ejecución lanzada: run_id {run}")
    t0 = time.time(); estado = None
    while time.time() - t0 < 1200:
        s = json.loads(cli("jobs", "get-run", str(run), "--output", "json").stdout)["state"]
        estado = (s.get("life_cycle_state"), s.get("result_state"))
        if s.get("life_cycle_state") in ("TERMINATED", "SKIPPED", "INTERNAL_ERROR"): break
        time.sleep(15)
    print(f"    estado final: {estado} ({int(time.time()-t0)} s)")
    if estado != ("TERMINATED", "SUCCESS"):
        s = json.loads(cli("jobs", "get-run", str(run), "--output", "json").stdout)
        raise SystemExit(f"ALTO: la ejecución no terminó con éxito ({s['state'].get('state_message','')[:300]}). La tabla sigue en la versión {ver} si el CREATE OR REPLACE no llegó a correr.")

    # --- Fase 5 ---
    cols_n, _ = sql(f"SELECT * FROM {a.tabla} LIMIT 0")
    esperado = [mapa.get(c, c) for c in cols_prev0]
    ok = sorted(esperado) == sorted(cols_n)   # el orden de columnas puede cambiar si el notebook lo define distinto
    print(f"[5] columnas previas={cols_prev0} -> nuevas={cols_n}; esquema como se esperaba: {ok}")
    if not ok:
        raise SystemExit("ALTO: el esquema nuevo no es el previo con los nombres cambiados.")
    com_new = [mapa.get(c, c) for c in com_prev]   # mismas columnas y mismo orden que la huella previa, con los nombres nuevos
    _, fp1 = sql(f"SELECT count(*), {huella(com_new)}, count(DISTINCT {next(iter(mapa.values()))}) FROM {a.tabla}")
    _, hv = sql(f"SELECT max(version) FROM (DESCRIBE HISTORY {a.tabla})")
    print(f"    huella nueva  (filas, hash, RUT distintos): {fp1[0]}  | versión Delta nueva = {hv[0][0]} (previa {ver})")
    if list(fp0[0]) == list(fp1[0]):
        print("OK: contenido IDÉNTICO al previo (mismas filas, mismo hash de todas las columnas salvo auditoría, mismos RUT distintos)."); return
    print("AVISO: la huella difiere (puede haber datos nuevos en la fuente). Intento comparar contra la versión previa por viaje en el tiempo…")
    try:
        inv = {v: k for k, v in mapa.items()}
        prev_sel = ", ".join(f"CAST({inv.get(c, c)} AS STRING) AS {c}" for c in com_new)
        new_sel = ", ".join(f"CAST({c} AS STRING) AS {c}" for c in com_new)
        cols, rows = sql(f"WITH p AS (SELECT {prev_sel} FROM {a.tabla} VERSION AS OF {ver}), n AS (SELECT {new_sel} FROM {a.tabla}) "
                         "SELECT (SELECT count(*) FROM p) filas_previas, (SELECT count(*) FROM n) filas_nuevas, "
                         "(SELECT count(*) FROM (SELECT * FROM p EXCEPT SELECT * FROM n)) solo_previas, (SELECT count(*) FROM (SELECT * FROM n EXCEPT SELECT * FROM p)) solo_nuevas")
        r = dict(zip(cols, [int(x) for x in rows[0]])); print("    " + " | ".join(f"{k}={v}" for k, v in r.items()))
        tope = max(1, int(0.005 * max(r['filas_previas'], 1)))
        if r['solo_previas'] > tope or r['solo_nuevas'] > tope:
            print(f"ALTO: diferencias de filas por encima de 0,5 % (tope {tope})."); sys.exit(3)
        print("OK con diferencias menores (revisar si hay datos nuevos en la fuente).")
    except SystemExit as e:
        if e.code == 3: raise
        print("ALTO: la huella difiere y no hay versión previa para comparar. Revisar manualmente.", e); sys.exit(3)


if __name__ == "__main__":
    try: sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass
    main()

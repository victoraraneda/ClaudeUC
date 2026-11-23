import sys, json, subprocess, os, time
WH="df8d6251c0eb71da"
CLI=r"C:\databricks_cli\databricks.exe"
env=dict(os.environ, DATABRICKS_CLI_DO_NOT_EXECUTE_NEWER_VERSION="1")
def run(sql):
    body=json.dumps({"warehouse_id":WH,"statement":sql,"wait_timeout":"50s","disposition":"INLINE","format":"JSON_ARRAY"})
    import tempfile
    f=tempfile.NamedTemporaryFile("w",suffix=".json",delete=False,encoding="utf-8"); f.write(body); f.close()
    r=subprocess.run([CLI,"api","post","/api/2.0/sql/statements","-p","DEFAULT","--json","@"+f.name],capture_output=True,text=True,env=env)
    os.unlink(f.name)
    d=json.loads(r.stdout)
    while d["status"]["state"] in("PENDING","RUNNING"):
        time.sleep(3)
        r=subprocess.run([CLI,"api","get","/api/2.0/sql/statements/"+d["statement_id"],"-p","DEFAULT"],capture_output=True,text=True,env=env)
        d=json.loads(r.stdout)
    if d["status"]["state"]!="SUCCEEDED": raise Exception(json.dumps(d["status"]))
    return d.get("result",{}).get("data_array",[])
if __name__=="__main__":
    for row in run(sys.stdin.read()): print("\t".join("" if c is None else str(c) for c in row))

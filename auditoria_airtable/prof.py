import collections, json, sys
from concurrent.futures import ThreadPoolExecutor
from sql import run
rows=[l.rstrip("\n").split("\t") for l in open("inv.tsv",encoding="utf-8")]
t=collections.OrderedDict()
for cat,sch,tab,col,typ,pos in rows: t.setdefault((cat,sch,tab),[]).append((col,typ))
NULLISH="('n/a','na','null','none','nan','undefined','-','--','.','sin dato','sin datos','s/i','nd','n/d','#n/a')"
M={
 "lead":  r"@C@ RLIKE r'^\s'",
 "trail": r"@C@ RLIKE r'\s$'",
 "dblsp": r"@C@ RLIKE r'\S\s{2,}\S'",
 "nl":    r"@C@ RLIKE r'[\r\n]'",
 "tab":   r"@C@ RLIKE r'\t'",
 "uniws": r"@C@ RLIKE r'[\x{00A0}\x{200B}-\x{200D}\x{2060}\x{FEFF}\x{2000}-\x{200A}\x{202F}\x{3000}]'",
 "empty": "trim(@C@) = ''",
 "nullish": "lower(trim(@C@)) IN "+NULLISH,
 "mojibake": r"@C@ RLIKE r'(\x{00C3}[\x{0080}-\x{00BF}]|\x{00C2}[\x{00A0}-\x{00BF}]|\x{00E2}\x{20AC})'",
 "replchar": r"@C@ RLIKE r'\x{FFFD}'",
 "ctrl":  r"@C@ RLIKE r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]'",
 "curly": r"@C@ RLIKE r'[\x{2018}\x{2019}\x{201C}\x{201D}\x{2013}\x{2014}]'",
 "qmark": r"@C@ RLIKE r'\p{L}\?\p{L}'",
 "nfd":   r"@C@ RLIKE r'[\x{0300}-\x{036F}]'",
}
def build(k):
    cat,sch,tab=k; cols=t[k]
    sel=["count(*) AS n"]
    for i,(col,typ) in enumerate(cols):
        q="`"+col+"`"
        sel.append(f"count({q}) AS c{i}_nn")
        if typ=="STRING":
            for m,p in M.items(): sel.append(f"count_if({p.replace('@C@',q)}) AS c{i}_{m}")
    idc=[c for c,_ in cols if c.lower()=="id"]
    if idc:
        q="`"+idc[0]+"`"
        sel+= [f"count(DISTINCT {q}) AS id_distinct", f"count_if({q} IS NULL) AS id_null",
               f"count_if({q} IS NOT NULL AND NOT {q} RLIKE r'^rec[A-Za-z0-9]{{14}}$') AS id_badfmt"]
    return f"SELECT {', '.join(sel)} FROM `{cat}`.`{sch}`.`{tab}`"
def work(k):
    try: return k,run(build(k))[0],None
    except Exception as e: return k,None,str(e)[:300]
if __name__=="__main__":
    prev=json.load(open("profile_raw.json"))
    out={k:v for k,v in prev.items() if "res" in v}
    keys=[k for k in t if len(t[k])>2 and "|".join(k) not in out]
    with ThreadPoolExecutor(4) as ex:
        for k,res,err in ex.map(work,keys):
            out["|".join(k)]={"err":err} if err else {"res":res}
            print(k[1],k[2][:40],"ERR "+err if err else "ok",flush=True)
    json.dump(out,open("profile_raw.json","w"))

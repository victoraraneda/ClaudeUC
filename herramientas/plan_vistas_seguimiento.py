"""Seguimiento del plan de las 70 vistas: cumplimiento por el estado de las tareas en ClickUp y Gantt por persona.

Entradas
  --base      planes/plan_vistas/linea_base_AAAA-MM-DD.csv   tareas con fecha del plan (id;persona;nombre;tipo;paso;vista;vencimiento_base;prioridad;url)
  --config    planes/plan_vistas/config.json                  inicio del plan, hitos, feriados y barras de trabajo propuestas por persona
  --abiertas  planes/dailys/AAAA-MM-DD_tareas.csv             tareas ABIERTAS de los cinco (paso 2c de la skill resumen-daily)
  --cerradas  planes/dailys/AAAA-MM-DD_cerradas.csv           opcional: tareas cerradas desde la línea base (persona;id;nombre;estado;cerrada)
  --hoy       AAAA-MM-DD
Salidas (en planes/plan_vistas/ con el prefijo AAAA-MM-DD): _cumplimiento.xlsx, _gantt.xlsx y _gantt.pdf. Imprime el bloque Markdown de cumplimiento.
Regla: una tarea está cumplida cuando ClickUp la tiene cerrada (no depende de lo que se diga). Sin datos personales: solo nombres de tareas y del equipo.
Uso: python -X utf8 herramientas/plan_vistas_seguimiento.py --hoy 2026-12-03 --abiertas planes/dailys/2026-12-03_tareas.csv --cerradas planes/dailys/2026-12-03_cerradas.csv"""
import argparse, csv, datetime as dt, html, json, os, pathlib, subprocess, tempfile, time
from collections import Counter, defaultdict
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

D = dt.date.fromisoformat
ORDEN = ["Victor Araneda", "Ignacio Marín", "Karina Oportus", "Belén Zelada", "Patricio Alarcón"]
CARGO = {"Victor Araneda": "Analista Senior", "Ignacio Marín": "Analista", "Karina Oportus": "Analista", "Belén Zelada": "Analista", "Patricio Alarcón": "Analista QA"}
COL = {"Gestión": "2F5597", "Construir o corregir": "548235", "QA": "C55A11", "Paso a PROD": "7030A0", "Depósito SFTP": "1F8A8A", "Producto": "7F6000", "Hito": "C00000", "Oleadas de las 41 vistas": "8EA9DB", "Propuesta": "9DC3E6"}
CAT_PASO = {"Construir": "Construir o corregir", "Corregir": "Construir o corregir", "QA DEV": "QA", "QA PROD": "QA", "Paso a PROD": "Paso a PROD", "Depositar en SFTP": "Depósito SFTP"}
HECHO, VENCIDA = "C6E0B4", "C00000"


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def sid(url): return url.rsplit("/", 1)[-1]


NOLAB = set()  # días sin trabajo (feriados y días libres de config.json)


def habiles(a, b):
    n, d = 0, a
    while d < b:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d not in NOLAB: n += 1
    return n


def estado_tareas(base, abiertas, cerradas, hoy):
    ab = {sid(r["url"]): r for r in abiertas}
    ce = {r["id"]: r for r in cerradas}
    out = []
    for b in base:
        t = dict(b); vb = D(b["vencimiento_base"])
        if b["id"] in ce:
            fc = D(ce[b["id"]]["cerrada"][:10]); t["estado"] = ce[b["id"]]["estado"]; t["venc"] = vb; t["cerrada"] = fc
            t["clase"] = "Cerrada a tiempo" if fc <= vb else "Cerrada con atraso"
        elif b["id"] in ab:
            a = ab[b["id"]]; t["estado"] = a["estado"]; t["venc"] = D(a["vencimiento"]) if a["vencimiento"] else vb; t["cerrada"] = None
            t["clase"] = "Abierta vencida" if t["venc"] < hoy else ("Vence hoy" if t["venc"] == hoy else "Abierta en plazo")
        else:
            t["estado"] = "sin información"; t["venc"] = vb; t["cerrada"] = None; t["clase"] = "Sin información"
        t["movida"] = t["venc"] != vb
        t["atraso"] = habiles(t["venc"], hoy) if t["clase"] == "Abierta vencida" else 0
        out.append(t)
    return out


def resumen(ts, hoy):
    por = {}
    for p in ORDEN + ["Total"]:
        x = [t for t in ts if p == "Total" or t["persona"] == p]
        due = [t for t in x if D(t["vencimiento_base"]) <= hoy]
        cer = [t for t in x if t["clase"].startswith("Cerrada")]
        cd = [t for t in due if t["clase"].startswith("Cerrada")]
        por[p] = {"total": len(x), "cerradas": len(cer), "vencen_a_hoy": len(due), "cerradas_de_esas": len(cd),
                  "a_tiempo": sum(1 for t in due if t["clase"] == "Cerrada a tiempo"), "con_atraso": sum(1 for t in due if t["clase"] == "Cerrada con atraso"),
                  "vencidas_abiertas": sum(1 for t in x if t["clase"] == "Abierta vencida"), "vencen_hoy": sum(1 for t in x if t["clase"] == "Vence hoy"),
                  "adelantadas": sum(1 for t in cer if D(t["vencimiento_base"]) > hoy), "movidas": sum(1 for t in x if t["movida"]),
                  "sin_info": sum(1 for t in x if t["clase"] == "Sin información"),
                  "proximas_5": sum(1 for t in x if t["clase"] == "Abierta en plazo" and t["venc"] <= hoy + dt.timedelta(days=7))}
    return por


def pct(a, b): return f"{round(100 * a / b)} %" if b else "—"


def bloque_md(res, ts, hoy):
    L = [f"| Persona | Tareas del plan | Cerradas | Vencían a hoy | Cumplidas de esas | % cumplimiento | A tiempo | Vencidas abiertas | Vencen hoy | Adelantadas | Fechas movidas |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for p in ORDEN + ["Total"]:
        r = res[p]
        L.append(f"| {'**Total**' if p == 'Total' else p} | {r['total']} | {r['cerradas']} | {r['vencen_a_hoy']} | {r['cerradas_de_esas']} | {pct(r['cerradas_de_esas'], r['vencen_a_hoy'])} | {pct(r['a_tiempo'], r['vencen_a_hoy'])} | {r['vencidas_abiertas']} | {r['vencen_hoy']} | {r['adelantadas']} | {r['movidas']} |")
    L.append("")
    paso = Counter(); cer = Counter()
    for t in ts:
        k = t["paso"] or "Tareas de producto"; paso[k] += 1
        if t["clase"].startswith("Cerrada"): cer[k] += 1
    L.append("Por paso: " + "; ".join(f"{k} {cer[k]}/{paso[k]}" for k, _ in paso.most_common()) + ".")
    ven = sorted([t for t in ts if t["clase"] == "Abierta vencida"], key=lambda t: (-t["atraso"], t["persona"]))
    if ven:
        L.append("\nVencidas y abiertas: " + "; ".join(f"{t['persona'].split()[0]} [{t['nombre'][:45]}]({t['url']}) ({t['atraso']} d hábiles de atraso)" for t in ven[:12]) + ("…" if len(ven) > 12 else "") + ".")
    hoyt = [t for t in ts if t["clase"] == "Vence hoy"]
    if hoyt:
        L.append("\nVencen hoy: " + "; ".join(f"{t['persona'].split()[0]} [{t['nombre'][:45]}]({t['url']}) (`{t['estado']}`)" for t in hoyt[:12]) + ("…" if len(hoyt) > 12 else "") + ".")
    return "\n".join(L)


hf = Font(bold=True, color="FFFFFF"); hfill = PatternFill("solid", fgColor="1F3864")
thin = Side(style="thin", color="D9D9D9"); bd = Border(left=thin, right=thin, top=thin, bottom=thin)


def excel_cumplimiento(ts, res, hoy, ruta):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Resumen"
    ws.append([f"Cumplimiento del plan de las 70 vistas al {hoy:%d-%m-%Y}, según el estado de las tareas en ClickUp"]); ws["A1"].font = Font(bold=True, size=13, color="1F3864")
    ws.append(["% cumplimiento = tareas cerradas entre las que ya debían estar hechas (fecha base ≤ hoy). Una tarea cuenta como cumplida solo si ClickUp la tiene cerrada."]); ws["A2"].font = Font(italic=True, size=9)
    enc = ["Persona", "Cargo", "Tareas del plan", "Cerradas", "Vencían a hoy", "Cumplidas de esas", "% cumplimiento", "% a tiempo", "Vencidas abiertas", "Vencen hoy", "Adelantadas", "Fechas movidas", "Sin información"]
    for i, h in enumerate(enc, 1):
        c = ws.cell(4, i, h); c.font = hf; c.fill = hfill; c.alignment = Alignment(wrap_text=True, vertical="center")
    for p in ORDEN + ["Total"]:
        r = res[p]
        ws.append([p, CARGO.get(p, ""), r["total"], r["cerradas"], r["vencen_a_hoy"], r["cerradas_de_esas"], pct(r["cerradas_de_esas"], r["vencen_a_hoy"]), pct(r["a_tiempo"], r["vencen_a_hoy"]), r["vencidas_abiertas"], r["vencen_hoy"], r["adelantadas"], r["movidas"], r["sin_info"]])
    for i, w in enumerate([20, 16, 12, 10, 12, 14, 14, 12, 14, 11, 12, 13, 14], 1): ws.column_dimensions[get_column_letter(i)].width = w
    wd = wb.create_sheet("Detalle")
    for i, h in enumerate(["Persona", "Tarea", "Tipo", "Paso", "Vista", "Prioridad", "Fecha base", "Fecha actual", "¿Movida?", "Estado en ClickUp", "Cerrada el", "Clasificación", "Días hábiles de atraso", "Enlace"], 1):
        c = wd.cell(1, i, h); c.font = hf; c.fill = hfill
    for t in sorted(ts, key=lambda t: (ORDEN.index(t["persona"]), t["vencimiento_base"])):
        wd.append([t["persona"], t["nombre"], t["tipo"], t["paso"], t["vista"], t["prioridad"], D(t["vencimiento_base"]), t["venc"], "sí" if t["movida"] else "", t["estado"], t["cerrada"], t["clase"], t["atraso"] or "", t["url"]])
        r = wd.max_row
        for c in (7, 8, 11): wd.cell(r, c).number_format = "DD-MM-YYYY"
        col = {"Cerrada a tiempo": "C6E0B4", "Cerrada con atraso": "FFE699", "Abierta vencida": "F4B183", "Vence hoy": "FFF2CC"}.get(t["clase"])
        if col: wd.cell(r, 12).fill = PatternFill("solid", fgColor=col)
    for i, w in enumerate([18, 70, 10, 18, 40, 12, 12, 12, 9, 16, 12, 20, 12, 44], 1): wd.column_dimensions[get_column_letter(i)].width = w
    wd.freeze_panes = "A2"; wd.auto_filter.ref = f"A1:N{wd.max_row}"
    wb.save(ruta)


def filas_gantt(p, ts, cfg, hoy):
    """Filas: hitos, barras del plan y tareas de ClickUp con su estado."""
    f = []
    for h in cfg["hitos"]: f.append((h["etiqueta"], "Hito", "marks", {D(h["fecha"]): [("pend", 1)]}))
    for b in cfg["barras"].get(p, []): f.append((b["etiqueta"], b["categoria"], "bar", (D(b["inicio"]), D(b["fin"]))))
    for m in cfg.get("marcas", {}).get(p, []): f.append((m["etiqueta"], m["categoria"], "marks", {D(x): [("pend", 1)] for x in m["fechas"]}))
    mine = [t for t in ts if t["persona"] == p]
    for paso in ["Construir", "Corregir", "QA DEV", "Paso a PROD", "QA PROD", "Depositar en SFTP"]:
        x = [t for t in mine if t["paso"] == paso]
        if not x: continue
        d = defaultdict(list)
        for t in x: d[t["venc"]].append(est_celda(t))
        hechas = sum(1 for t in x if t["clase"].startswith("Cerrada"))
        f.append((f"{paso} de vistas ({hechas}/{len(x)} cerradas)", CAT_PASO[paso], "marks", {k: [(e, 1) for e in v] for k, v in d.items()}))
    for t in sorted([t for t in mine if not t["paso"]], key=lambda t: t["venc"]):
        f.append((f"ClickUp: {t['nombre'][:46]}", "Producto", "marks", {t["venc"]: [(est_celda(t), 1)]}))
    return f


def est_celda(t):
    if t["clase"].startswith("Cerrada"): return "hecha"
    if t["clase"] == "Abierta vencida": return "vencida"
    return "pend"


def agrupar_antes(tipo, datos, ini, ANTES):
    if tipo == "bar":
        a, b = datos
        return (ANTES if a < ini else a, b) if b >= ini or a < ini else datos
    out = defaultdict(list)
    for k, v in datos.items(): out[ANTES if k < ini else k] += v
    return out


def celda(tipo, datos, d):
    """Devuelve (color, texto) o None."""
    if tipo == "bar": return (None, "") if datos[0] <= d <= datos[1] else None
    est = datos.get(d)
    if not est: return None
    e = [x[0] for x in est]; n = len(e); h = e.count("hecha"); v = e.count("vencida")
    if v: return ("vencida", f"!{v}" if n > 1 else "!")
    if h == n: return ("hecha", "✓" if n == 1 else f"✓{n}")
    return ("pend", (f"{h}/{n}✓" if h else (str(n) if n > 1 else "")))


def generar_gantt(ts, cfg, hoy, prefijo, base_dir):
    ini, fin = D(cfg["ventana"][0]), D(cfg["ventana"][1]); ini_plan = D(cfg["inicio_plan"])
    fer = {D(k): v for k, v in cfg["feriados"].items()}
    med = {D(k): v for k, v in cfg.get("medios_dias", {}).items()}
    ini = max(ini, ini_plan)
    dias = [ini + dt.timedelta(days=i) for i in range((fin - ini).days + 1) if (ini + dt.timedelta(days=i)).weekday() < 5]
    ANTES = dt.date.min  # columna que agrupa todo lo anterior al inicio del plan
    G = {p: [(l, c, t, agrupar_antes(t, d, ini, ANTES)) for l, c, t, d in filas_gantt(p, ts, cfg, hoy)] for p in ORDEN}
    dias = [ANTES] + dias
    wb = openpyxl.Workbook(); wb.remove(wb.active)
    for p in ORDEN:
        ws = wb.create_sheet(p.split()[0])
        ws.cell(1, 1, f"{p} ({CARGO[p]}) · estado al {hoy:%d-%m-%Y}").font = Font(bold=True, size=13, color="1F3864")
        ws.cell(2, 1, "Inicio del plan: %s. Verde claro con ✓ = tarea cerrada en ClickUp; rojo oscuro con ! = abierta y vencida; color del tipo = pendiente; número = cantidad de tareas ese día; rosado = feriado o día libre; amarillo = medio día; gris «Antes» = lo anterior al inicio del plan (3 al 8-dic); azul oscuro = hoy." % f"{ini_plan:%d-%m-%Y}").font = Font(italic=True, size=9)
        ws.cell(4, 1, "Actividad"); ws.cell(4, 2, "Tipo")
        for i, d in enumerate(dias):
            ws.cell(3, 3 + i, "" if d == ANTES else (f"{d:%d-%m}" if d.weekday() == 0 or i == 1 else "")).font = Font(bold=True, size=8)
            c = ws.cell(4, 3 + i, "Antes" if d == ANTES else f"{'LMXJV'[d.weekday()]}\n{d.day}"); c.alignment = Alignment(horizontal="center", wrap_text=True)
            ws.column_dimensions[get_column_letter(3 + i)].width = 4.2
        for c in range(1, 3 + len(dias)):
            ws.cell(4, c).font = hf; ws.cell(4, c).fill = PatternFill("solid", fgColor="C00000" if (c >= 3 and dias[c - 3] == hoy) else "1F3864")
        ws.column_dimensions["A"].width = 78; ws.column_dimensions["B"].width = 22
        for j, (lab, cat, tipo, datos) in enumerate(G[p]):
            r = 5 + j; ws.cell(r, 1, lab).alignment = Alignment(wrap_text=True, vertical="center"); ws.cell(r, 2, cat); ws.row_dimensions[r].height = 28
            for i, d in enumerate(dias):
                c = ws.cell(r, 3 + i); c.border = bd
                if d in fer: c.fill = PatternFill("solid", fgColor="F8CBAD")
                elif d in med: c.fill = PatternFill("solid", fgColor="FFE699")
                elif d == ANTES: c.fill = PatternFill("solid", fgColor="E7E6E6")
                x = celda(tipo, datos, d)
                if x:
                    k, txt = x
                    color = {"hecha": HECHO, "vencida": VENCIDA}.get(k, COL[cat]) if k else COL[cat]
                    c.fill = PatternFill("solid", fgColor=color)
                    if txt: c.value = txt; c.font = Font(bold=True, color="1F3864" if k == "hecha" else "FFFFFF", size=8); c.alignment = Alignment(horizontal="center", vertical="center")
        ws.freeze_panes = "C5"
    wb.save(str(base_dir / f"{prefijo}_gantt.xlsx"))
    # HTML -> PDF
    leyenda = "".join(f"<span class='lg'><span class='sw' style='background:#{c}'></span>{html.escape(k)}</span>" for k, c in COL.items())
    leyenda += f"<span class='lg'><span class='sw' style='background:#{HECHO}'></span>Cerrada en ClickUp (✓)</span><span class='lg'><span class='sw' style='background:#{VENCIDA}'></span>Abierta y vencida (!)</span>"
    css = ("@page{size:A4 landscape;margin:9mm}body{font-family:Segoe UI,Arial,sans-serif;font-size:8.5pt;color:#222}h1{font-size:14pt;color:#1F3864;margin:0 0 4px}h2{font-size:12pt;color:#1F3864;margin:0 0 6px}p{margin:2px 0}"
           "section{page-break-after:always}table.g{border-collapse:collapse;width:100%;table-layout:fixed}table.g td,table.g th{border:1px solid #d9d9d9;padding:0;height:17px;overflow:hidden}"
           "th.a,td.a{width:250px;text-align:left;padding:1px 4px;font-size:7.4pt;white-space:normal;line-height:1.1}th.s{background:#1F3864;color:#fff;font-size:6.8pt}"
           "th.d{background:#D9E1F2;font-size:5.8pt;font-weight:400;line-height:1}th.d.f{background:#F8CBAD}th.d.h{background:#C00000;color:#fff}td.f{background:#F8CBAD}td.p{background:#E7E6E6}td.m{background:#FFE699}th.d.m{background:#FFE699}.sw{display:inline-block;width:8px;height:8px;margin-right:4px;vertical-align:middle}.lg{margin-right:12px;font-size:8pt;white-space:nowrap}")
    cuerpo = [f"<section><h1>Gantt del plan de las 70 vistas, por persona · estado al {hoy:%d-%m-%Y}</h1>",
              f"<p>Inicio del plan: <b>{ini_plan:%A %d-%m-%Y}</b> (la columna gris «Antes» junta todo lo anterior: 3 al 8 dic). Solo días hábiles; rosado = feriado o día libre (7, 8, 24, 25-dic y 1-ene); amarillo = se trabaja hasta el mediodía (23 y 31-dic). Los colores de cumplimiento salen del estado de cada tarea en ClickUp.</p>",
              f"<p style='margin-top:6px'>{leyenda}</p>",
              "<p style='margin-top:6px'><b>Cómo leer:</b> una barra continua es trabajo del plan (propuesta). Una celda con marca es una tarea de ClickUp en su fecha de vencimiento: color del tipo = pendiente; verde claro con ✓ = cerrada; rojo con ! = abierta y vencida; el número es la cantidad de tareas ese día. Las tareas de ClickUp solo tienen fecha de vencimiento, no de inicio.</p></section>"]
    for p in ORDEN:
        sem = []
        for i, d in enumerate(dias):
            if d == ANTES: sem.append([d, 1])
            elif d.weekday() == 0 or i == 1: sem.append([d, 1])
            else: sem[-1][1] += 1
        h = [f"<section><h2>{html.escape(p)} ({CARGO[p]})</h2><table class='g'><thead><tr><th class='a' rowspan='2'>Actividad</th>" + "".join(f"<th colspan='{n}' class='s'>{'Antes' if d == ANTES else f'{d:%d-%m}'}</th>" for d, n in sem) + "</tr><tr>"
             + "".join(f"<th class='d{' f' if d in fer else (' m' if d in med else (' h' if d == hoy else ''))}'>{'' if d == ANTES else 'LMXJV'[d.weekday()] + '<br>' + str(d.day)}</th>" for d in dias) + "</tr></thead><tbody>"]
        for lab, cat, tipo, datos in G[p]:
            h.append(f"<tr><td class='a'><span class='sw' style='background:#{COL[cat]}'></span>{html.escape(lab)}</td>")
            for d in dias:
                x = celda(tipo, datos, d); cls = "f" if d in fer else ("m" if d in med else ("p" if d == ANTES else ""))
                if x:
                    k, txt = x; color = {"hecha": HECHO, "vencida": VENCIDA}.get(k, COL[cat]) if k else COL[cat]
                    fg = "#1F3864" if k == "hecha" else "#fff"
                    h.append(f"<td style='background:#{color};color:{fg};text-align:center;font-weight:700;font-size:6.5pt'>{html.escape(txt)}</td>")
                else: h.append(f"<td class='{cls}'></td>")
            h.append("</tr>")
        h.append("</tbody></table></section>"); cuerpo.append("".join(h))
    doc = f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>Gantt</title><style>{css}</style></head><body>{''.join(cuerpo)}</body></html>"
    tmp = pathlib.Path(tempfile.mkdtemp()) / "gantt.html"; tmp.write_text(doc, encoding="utf-8")
    salida = base_dir / f"{prefijo}_gantt.pdf"
    if salida.exists(): salida.unlink()
    nav = next((p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Google\Chrome\Application\chrome.exe"] if pathlib.Path(p).exists()), None)
    if not nav: print("AVISO: no hay Edge ni Chrome; se omitió el PDF de la Gantt"); return
    pr = subprocess.Popen([nav, "--headless=new", "--disable-gpu", f"--user-data-dir={tempfile.mkdtemp()}", "--no-pdf-header-footer", f"--print-to-pdf={salida}", tmp.as_uri()], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    ult, est = -1, 0
    for _ in range(90):
        time.sleep(1); tam = salida.stat().st_size if salida.exists() else 0
        est = est + 1 if (tam > 0 and tam == ult) else 0; ult = tam
        if est >= 2: break
    if pr.poll() is None: pr.kill()


def main():
    try: os.sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass
    ap = argparse.ArgumentParser()
    for a in ["--base", "--config", "--abiertas", "--hoy"]: ap.add_argument(a, required=(a in ("--abiertas", "--hoy")))
    ap.add_argument("--cerradas"); x = ap.parse_args()
    raiz = pathlib.Path(__file__).resolve().parent.parent
    base_p = pathlib.Path(x.base) if x.base else sorted((raiz / "planes" / "plan_vistas").glob("linea_base_*.csv"))[-1]
    cfg_p = pathlib.Path(x.config) if x.config else raiz / "planes" / "plan_vistas" / "config.json"
    hoy = D(x.hoy); cfg = json.load(open(cfg_p, encoding="utf-8"))
    NOLAB.update(D(k) for k in cfg["feriados"])
    ex = set(cfg.get("excluir_ids", {}).get("ids", []))
    base = [b for b in leer(base_p) if b["id"] not in ex]
    ts = estado_tareas(base, leer(x.abiertas), leer(x.cerradas) if x.cerradas and os.path.exists(x.cerradas) else [], hoy)
    res = resumen(ts, hoy); salida = raiz / "planes" / "plan_vistas"
    excel_cumplimiento(ts, res, hoy, str(salida / f"{hoy:%Y-%m-%d}_cumplimiento.xlsx"))
    import plan_vistas_gantt
    plan_vistas_gantt.generar(ts, cfg, hoy, f"{hoy:%Y-%m-%d}", salida, res)
    print(f"ARCHIVOS: {salida}\\{hoy:%Y-%m-%d}_cumplimiento.xlsx | _gantt.xlsx | _gantt.pdf | tareas del plan: {len(ts)} | sin información: {res['Total']['sin_info']}")
    print(bloque_md(res, ts, hoy))


if __name__ == "__main__":
    main()

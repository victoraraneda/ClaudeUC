"""Gantt legible del plan de las 70 vistas: una fila por tarea, un color por persona, horas de la jornada y estado de ClickUp.
Lo usa plan_vistas_seguimiento.py (no se ejecuta solo). Salidas: AAAA-MM-DD_gantt.xlsx y AAAA-MM-DD_gantt.pdf (A3 horizontal).
Jornada (definida por Victor, 2026-12-09 y ajustada el 2026-12-11): lunes 9:00 a 16:00 (7 h, reunión de dirección), martes y jueves 9:00 a 17:20 menos unas 4 h de presentaciones de la dirección (4,3 h), miércoles 9:00 a 17:20 (8,3 h) y viernes 9:00 a 14:30 (5,5 h); los medios días cuentan 3 h (9:00 a 12:00); los días libres 0 h."""
import datetime as dt, html, pathlib, subprocess, tempfile, time
from collections import defaultdict, Counter
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

D = dt.date.fromisoformat
ORDEN = ["Victor Araneda", "Ignacio Marín", "Karina Oportus", "Belén Zelada", "Patricio Alarcón"]
CARGO = {"Victor Araneda": "Analista Senior", "Ignacio Marín": "Analista", "Karina Oportus": "Analista", "Belén Zelada": "Analista", "Patricio Alarcón": "Analista QA"}
# un color fuerte y uno claro por persona (distinguibles entre sí)
CP = {"Victor Araneda": ("1F3864", "B4C6E7"), "Ignacio Marín": ("C55A11", "F8CBAD"), "Karina Oportus": ("2E7D32", "C5E0B4"), "Belén Zelada": ("7030A0", "D9C3E8"), "Patricio Alarcón": ("00838F", "B2DFDB")}
ABR = {"Construir": "C", "Corregir": "Co", "QA DEV": "QD", "Paso a PROD": "PP", "QA PROD": "QP", "Depositar en SFTP": "SF"}
PASOS = ["Construir", "Corregir", "QA DEV", "Paso a PROD", "QA PROD", "Depositar en SFTP"]
ROJO = "C00000"; LIBRE = "F4B6B6"; MEDIO = "FFE699"; GRIS = "E7E6E6"
thin = Side(style="thin", color="BFBFBF"); bd = Border(left=thin, right=thin, top=thin, bottom=thin)


def horas(d, fer, med):
    if d in fer: return 0.0
    if d < dt.date(2026, 12, 14): return 3.0 if d in med else (8 + 20 / 60 if d.weekday() < 4 else 5.5)  # jornada anterior a las restricciones del lunes 14-12
    if d in med: return min(3.0, {0: 7.0, 1: 25 / 3 - 4, 2: 25 / 3, 3: 25 / 3 - 4, 4: 5.5}[d.weekday()])
    return {0: 7.0, 1: 25 / 3 - 4, 2: 25 / 3, 3: 25 / 3 - 4, 4: 5.5}[d.weekday()]


def fh(x): return f"{x:.1f}".replace(".", ",")


def estado(t):
    if t["clase"].startswith("Cerrada"): return "hecha"
    if t["clase"] == "Abierta vencida": return "vencida"
    return "pend"


def etiqueta(t, prod=None):
    if t["paso"]: return f"{t['paso']}: {t['vista'] or t['nombre']}"
    nom = t["nombre"][:48]
    return f"{nom} · {prod[t['id']]}" if prod and t["id"] in prod and prod[t["id"]] not in nom else nom


def preparar(ts, cfg, hoy):
    ini_plan = D(cfg["inicio_plan"]); fin = D(cfg["ventana"][1])
    fer = {D(k): v for k, v in cfg["feriados"].items()}; med = {D(k): v for k, v in cfg.get("medios_dias", {}).items()}
    ANTES = dt.date.min
    dias = [ANTES] + [ini_plan + dt.timedelta(days=i) for i in range((fin - ini_plan).days + 1) if (ini_plan + dt.timedelta(days=i)).weekday() < 5]
    clamp = lambda d: ANTES if d < ini_plan else d
    G = {}
    for p in ORDEN:
        filas = []  # (grupo, etiqueta, tipo, datos, estado)
        for b in cfg["barras"].get(p, []):
            filas.append(("Plan de trabajo propuesto", b["etiqueta"], "bar", (clamp(D(b["inicio"])), D(b["fin"])), "plan"))
        for m in cfg.get("marcas", {}).get(p, []):
            filas.append(("Plan de trabajo propuesto", m["etiqueta"], "marks", {clamp(D(x)): "plan" for x in m["fechas"]}, "plan"))
        mine = [t for t in ts if t["persona"] == p]
        for paso in PASOS:
            for t in sorted([t for t in mine if t["paso"] == paso], key=lambda t: (t["venc"], t["vista"])):
                filas.append((f"Tareas de vistas · {paso}", etiqueta(t), "task", {clamp(t["venc"]): (estado(t), ABR[paso])}, estado(t)))
        for t in sorted([t for t in mine if not t["paso"]], key=lambda t: t["venc"]):
            filas.append(("Productos que necesitan las vistas", etiqueta(t, cfg.get("producto_de")), "task", {clamp(t["venc"]): (estado(t), "P")}, estado(t)))
        G[p] = filas
    return ini_plan, fer, med, ANTES, dias, G


def conteo_dia(G, p, dias):
    c = Counter()
    for g, l, tipo, datos, est in G[p]:
        if tipo == "task":
            for d in datos: c[d] += 1
    return c


def excel(ts, cfg, hoy, ruta, pre):
    ini_plan, fer, med, ANTES, dias, G = pre
    wb = openpyxl.Workbook(); ws0 = wb.active; ws0.title = "Equipo"
    ws0.cell(1, 1, f"Gantt del equipo · plan de las 70 vistas · estado al {hoy:%d-%m-%Y}").font = Font(bold=True, size=14, color="1F3864")
    ws0.cell(2, 1, "Jornada: lunes 9:00 a 16:00 (7 h); martes y jueves 4,3 h (unas 4 h son presentaciones de la dirección); miércoles 8,3 h; viernes 9:00 a 14:30 (5,5 h); medios días 3 h; días libres 0 h. Cada persona tiene su color; la celda lleva la abreviatura del paso; ✓ = cerrada en ClickUp, ! = abierta y vencida.").font = Font(italic=True, size=9)
    ws0.cell(4, 1, "Persona"); ws0.cell(4, 2, "Cargo")
    ws0.cell(5, 1, "Horas disponibles del equipo por día"); ws0.cell(5, 3, None)
    for i, d in enumerate(dias):
        c = ws0.cell(4, 3 + i, "Antes" if d == ANTES else f"{'LMXJV'[d.weekday()]}\n{d.day}/{d.month}"); c.alignment = Alignment(horizontal="center", wrap_text=True)
        ws0.column_dimensions[get_column_letter(3 + i)].width = 6.5
        if d != ANTES: ws0.cell(5, 3 + i, horas(d, fer, med)).number_format = "0.0"
    for c in range(1, 3 + len(dias)):
        ws0.cell(4, c).font = Font(bold=True, color="FFFFFF"); ws0.cell(4, c).fill = PatternFill("solid", fgColor=ROJO if (c >= 3 and dias[c - 3] == hoy) else "1F3864")
    ws0.column_dimensions["A"].width = 38; ws0.column_dimensions["B"].width = 16
    for j, p in enumerate(ORDEN):
        r = 6 + j; ws0.cell(r, 1, p).font = Font(bold=True, color="FFFFFF"); ws0.cell(r, 1).fill = PatternFill("solid", fgColor=CP[p][0]); ws0.cell(r, 2, CARGO[p])
        cd = conteo_dia(G, p, dias)
        for i, d in enumerate(dias):
            c = ws0.cell(r, 3 + i); c.border = bd
            if d in fer: c.fill = PatternFill("solid", fgColor=LIBRE)
            elif d in med: c.fill = PatternFill("solid", fgColor=MEDIO)
            if cd.get(d): c.value = cd[d]; c.fill = PatternFill("solid", fgColor=CP[p][0]); c.font = Font(bold=True, color="FFFFFF"); c.alignment = Alignment(horizontal="center")
    ws0.cell(12, 1, "Cada número es la cantidad de tareas de ClickUp con vencimiento ese día. Rosado = feriado o día libre; amarillo = medio día; «Antes» = vencían del 3 al 8-dic.").font = Font(italic=True, size=9)
    ws0.freeze_panes = "C5"
    for p in ORDEN:
        ws = wb.create_sheet(p.split()[0]); fuerte, claro = CP[p]
        mine = [t for t in ts if t["persona"] == p]; cer = sum(1 for t in mine if t["clase"].startswith("Cerrada")); ven = sum(1 for t in mine if t["clase"] == "Abierta vencida")
        ws.cell(1, 1, f"{p} ({CARGO[p]}) · estado al {hoy:%d-%m-%Y}").font = Font(bold=True, size=14, color="FFFFFF");
        for c in range(1, 3 + len(dias)): ws.cell(1, c).fill = PatternFill("solid", fgColor=fuerte)
        ws.cell(2, 1, f"{len(mine)} tareas del plan en ClickUp · {cer} cerradas · {ven} abiertas y vencidas. Color de {p.split()[0]} = tarea pendiente; color claro con ✓ = cerrada; rojo con ! = vencida; abreviaturas: C construir, Co corregir, QD QA DEV, PP paso a PROD, QP QA PROD, SF depósito SFTP, P producto.").font = Font(italic=True, size=9)
        ws.cell(4, 1, "Actividad (agrupada)"); ws.cell(4, 2, "Estado")
        ws.cell(5, 1, "Horas disponibles por día (jornada)"); ws.cell(6, 1, "Tareas con fecha ese día")
        cd = conteo_dia(G, p, dias)
        for i, d in enumerate(dias):
            c = ws.cell(4, 3 + i, "Antes" if d == ANTES else f"{'LMXJV'[d.weekday()]}\n{d.day}/{d.month}"); c.alignment = Alignment(horizontal="center", wrap_text=True)
            ws.column_dimensions[get_column_letter(3 + i)].width = 6.5
            if d != ANTES: ws.cell(5, 3 + i, horas(d, fer, med)).number_format = "0.0"
            ws.cell(6, 3 + i, cd.get(d) or None)
            for rr in (5, 6): ws.cell(rr, 3 + i).alignment = Alignment(horizontal="center"); ws.cell(rr, 3 + i).font = Font(size=8)
        for c in range(1, 3 + len(dias)):
            ws.cell(4, c).font = Font(bold=True, color="FFFFFF"); ws.cell(4, c).fill = PatternFill("solid", fgColor=ROJO if (c >= 3 and dias[c - 3] == hoy) else "1F3864")
        ws.column_dimensions["A"].width = 70; ws.column_dimensions["B"].width = 11
        r = 7; grupo = None
        for g, lab, tipo, datos, est in G[p]:
            if g != grupo:
                grupo = g; ws.cell(r, 1, g).font = Font(bold=True, color="FFFFFF");
                for c in range(1, 3 + len(dias)): ws.cell(r, c).fill = PatternFill("solid", fgColor="595959")
                r += 1
            ws.cell(r, 1, lab).alignment = Alignment(wrap_text=True, vertical="center"); ws.row_dimensions[r].height = 20
            ws.cell(r, 2, {"hecha": "cerrada", "vencida": "vencida", "pend": "pendiente", "plan": "plan"}[est])
            for i, d in enumerate(dias):
                c = ws.cell(r, 3 + i); c.border = bd
                if d in fer: c.fill = PatternFill("solid", fgColor=LIBRE)
                elif d in med: c.fill = PatternFill("solid", fgColor=MEDIO)
                elif d == ANTES: c.fill = PatternFill("solid", fgColor=GRIS)
                if tipo == "bar" and datos[0] <= d <= datos[1] and d not in fer: c.fill = PatternFill("solid", fgColor=claro); c.border = Border(top=Side(style="medium", color=fuerte), bottom=Side(style="medium", color=fuerte))
                elif tipo == "marks" and d in datos: c.fill = PatternFill("solid", fgColor=claro); c.value = "◆"; c.alignment = Alignment(horizontal="center")
                elif tipo == "task" and d in datos:
                    e, ab = datos[d]
                    c.fill = PatternFill("solid", fgColor={"hecha": claro, "vencida": ROJO}.get(e, fuerte))
                    c.value = ab + ("✓" if e == "hecha" else "!" if e == "vencida" else ""); c.font = Font(bold=True, size=8, color="1F3864" if e == "hecha" else "FFFFFF"); c.alignment = Alignment(horizontal="center", vertical="center")
            r += 1
        ws.freeze_panes = "C7"
    wb.save(ruta)


def pdf(ts, cfg, hoy, ruta, pre, resumen_por):
    ini_plan, fer, med, ANTES, dias, G = pre
    css = ("@page{size:A3 landscape;margin:10mm}body{font-family:Segoe UI,Arial,sans-serif;color:#222;font-size:10pt}h1{font-size:19pt;color:#1F3864;margin:0 0 6px}"
           "p{margin:3px 0}section{page-break-after:always}table.g{border-collapse:collapse;width:100%;table-layout:fixed}"
           "table.g td,table.g th{border:1px solid #cfcfcf;padding:0;height:21px;overflow:hidden}thead{display:table-header-group}tr{page-break-inside:avoid}"
           "td.a{width:380px;text-align:left;padding:1px 6px;font-size:9pt;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}th.a{width:380px;background:#1F3864;color:#fff;font-size:10pt}"
           "th.d{background:#1F3864;color:#fff;font-size:8pt;font-weight:600;line-height:1.05;height:30px}th.d.h{background:#C00000}th.d.l{background:#E8A0A0;color:#222}th.d.m{background:#FFE699;color:#222}"
           "td.l{background:#F4B6B6}td.m{background:#FFE699}td.p{background:#E7E6E6}td.hr{font-size:7.5pt;text-align:center;background:#F2F2F2;color:#444}td.cn{font-size:8pt;text-align:center;background:#F2F2F2;font-weight:700}"
           "tr.gr td{background:#595959;color:#fff;font-weight:700;font-size:9pt;padding:1px 6px;height:20px}.sw{display:inline-block;width:12px;height:12px;margin-right:5px;vertical-align:middle;border-radius:2px}"
           ".lg{margin-right:16px;font-size:10pt;white-space:nowrap}.band{color:#fff;padding:6px 12px;font-size:16pt;font-weight:700;margin-bottom:6px}.sum{font-size:11pt;margin:4px 0 8px}"
           "table.r{border-collapse:collapse;margin:8px 0}table.r td,table.r th{border:1px solid #bbb;padding:4px 9px;font-size:10.5pt}table.r th{background:#1F3864;color:#fff}")
    leg = "".join(f"<span class='lg'><span class='sw' style='background:#{CP[p][0]}'></span>{html.escape(p)} ({CARGO[p]})</span>" for p in ORDEN)
    leg2 = (f"<span class='lg'><span class='sw' style='background:#B4C6E7'></span>color claro con ✓ = cerrada en ClickUp</span><span class='lg'><span class='sw' style='background:#C00000'></span>rojo con ! = abierta y vencida</span>"
            f"<span class='lg'><span class='sw' style='background:#F4B6B6'></span>feriado o día libre</span><span class='lg'><span class='sw' style='background:#FFE699'></span>medio día (hasta las 12:00)</span><span class='lg'><span class='sw' style='background:#E7E6E6'></span>«Antes»: vencían del 3 al 8-dic</span>")
    abrs = "C construir · Co corregir · QD QA DEV · PP paso a PROD · QP QA PROD · SF depósito SFTP · P tarea de producto · ◆ marca del plan"

    def cab(con_hoy=True):
        sem = []
        for i, d in enumerate(dias):
            if d == ANTES: sem.append([d, 1])
            elif d.weekday() == 0 or i == 1: sem.append([d, 1])
            else: sem[-1][1] += 1
        t1 = "".join(f"<th colspan='{n}' class='d' style='background:#2F5597'>{'Antes' if d == ANTES else f'semana del {d:%d-%m}'}</th>" for d, n in sem)
        t2 = "".join(f"<th class='d{' l' if d in fer else (' m' if d in med else (' h' if d == hoy else ''))}'>{'' if d == ANTES else 'LMXJV'[d.weekday()] + '<br>' + str(d.day)}</th>" for d in dias)
        return f"<thead><tr><th class='a' rowspan='2'>Actividad</th>{t1}</tr><tr>{t2}</tr></thead>"

    def fila_hr():
        return "<tr><td class='a' style='font-size:8.5pt;color:#444'>Horas de jornada disponibles</td>" + "".join(f"<td class='hr'>{'' if d == ANTES else fh(horas(d, fer, med))}</td>" for d in dias) + "</tr>"

    S = []
    # portada y equipo
    S.append(f"<section><h1>Gantt del plan de las 70 vistas · estado de ClickUp al {hoy:%d-%m-%Y}</h1>"
             f"<p class='sum'>Inicio del plan: <b>miércoles {ini_plan:%d-%m-%Y}</b>. Meta del Coordinador: <b>29-ene-2027</b>. Jornada: <b>lunes hasta las 16:00</b> (7 h, reunión de dirección), <b>martes y jueves 4,3 h</b> (unas 4 h de presentaciones de la dirección), <b>miércoles 8,3 h</b> y <b>viernes 9:00 a 14:30</b> (5,5 h). Semana normal: 29,5 h. Sin trabajo: 7, 8, 24, 25-dic y 1-ene; el 23 y el 31-dic hasta las 12:00.</p><p>{leg}</p><p>{leg2}</p><p style='font-size:9pt;color:#444'>{abrs}</p>"
             "<table class='r'><tr><th>Persona</th><th>Cargo</th><th>Tareas del plan</th><th>Cerradas</th><th>Vencían a hoy</th><th>% cumplimiento</th><th>Abiertas y vencidas</th><th>Vencen hoy</th></tr>")
    for p in ORDEN:
        r = resumen_por[p]
        S.append(f"<tr><td style='border-left:8px solid #{CP[p][0]}'><b>{html.escape(p)}</b></td><td>{CARGO[p]}</td><td>{r['total']}</td><td>{r['cerradas']}</td><td>{r['vencen_a_hoy']}</td><td>{r['pct']}</td><td>{r['vencidas_abiertas']}</td><td>{r['vencen_hoy']}</td></tr>")
    r = resumen_por["Total"]
    S.append(f"<tr><td><b>Total</b></td><td></td><td>{r['total']}</td><td>{r['cerradas']}</td><td>{r['vencen_a_hoy']}</td><td>{r['pct']}</td><td>{r['vencidas_abiertas']}</td><td>{r['vencen_hoy']}</td></tr></table>")
    S.append("<h1 style='font-size:14pt;margin-top:10px'>Carga del equipo: tareas con vencimiento cada día (un color por persona)</h1><table class='g'>" + cab() + "<tbody>" + fila_hr())
    for h in cfg["hitos"]:
        d = max(D(h["fecha"]), ini_plan)
        S.append(f"<tr><td class='a'>◆ {html.escape(h['etiqueta'])}</td>" + "".join(f"<td style='background:#C00000;color:#fff;text-align:center;font-weight:700'>{'◆' if x == d else ''}</td>" if x == d else f"<td class='{'l' if x in fer else 'm' if x in med else 'p' if x == ANTES else ''}'></td>" for x in dias) + "</tr>")
    for p in ORDEN:
        cd = conteo_dia(G, p, dias)
        S.append(f"<tr><td class='a' style='border-left:8px solid #{CP[p][0]}'><b>{html.escape(p)}</b> · {CARGO[p]}</td>" + "".join(
            f"<td style='background:#{CP[p][0]};color:#fff;text-align:center;font-weight:700'>{cd[d]}</td>" if cd.get(d) else f"<td class='{'l' if d in fer else 'm' if d in med else 'p' if d == ANTES else ''}'></td>" for d in dias) + "</tr>")
    S.append("</tbody></table><p style='font-size:9pt;color:#444;margin-top:6px'>Cada número es la cantidad de tareas de ClickUp con vencimiento ese día; las tareas de ClickUp solo tienen fecha de vencimiento (no de inicio). El detalle de cada tarea está en las páginas de cada persona.</p></section>")
    # una sección por persona
    for p in ORDEN:
        fuerte, claro = CP[p]; r = resumen_por[p]
        S.append(f"<section><div class='band' style='background:#{fuerte}'>{html.escape(p)} · {CARGO[p]}</div><p class='sum'>{r['total']} tareas del plan en ClickUp · <b>{r['cerradas']} cerradas</b> · <b>{r['vencidas_abiertas']} abiertas y vencidas</b> · {r['vencen_hoy']} vencen hoy. Color {html.escape(p.split()[0])} = pendiente; color claro con ✓ = cerrada; rojo con ! = vencida. {abrs}.</p>"
                 "<table class='g'>" + cab() + "<tbody>" + fila_hr())
        cd = conteo_dia(G, p, dias)
        S.append("<tr><td class='a' style='font-size:8.5pt;color:#444'>Tareas con fecha ese día</td>" + "".join(f"<td class='cn'>{cd[d] if cd.get(d) else ''}</td>" for d in dias) + "</tr>")
        grupo = None
        for g, lab, tipo, datos, est in G[p]:
            if g != grupo:
                grupo = g; S.append(f"<tr class='gr'><td colspan='{1 + len(dias)}'>{html.escape(g)}</td></tr>")
            S.append(f"<tr><td class='a'>{html.escape(lab)}</td>")
            for d in dias:
                cls = "l" if d in fer else "m" if d in med else "p" if d == ANTES else ""
                if tipo == "bar" and datos[0] <= d <= datos[1] and d not in fer:
                    S.append(f"<td style='background:#{claro};border-top:3px solid #{fuerte};border-bottom:3px solid #{fuerte}'></td>")
                elif tipo == "marks" and d in datos: S.append(f"<td style='background:#{claro};text-align:center;font-weight:700'>◆</td>")
                elif tipo == "task" and d in datos:
                    e, ab = datos[d]; bg = {"hecha": claro, "vencida": "C00000"}.get(e, fuerte); fg = "#1F3864" if e == "hecha" else "#fff"
                    S.append(f"<td style='background:#{bg};color:{fg};text-align:center;font-weight:700;font-size:8.5pt'>{ab}{'✓' if e == 'hecha' else '!' if e == 'vencida' else ''}</td>")
                else: S.append(f"<td class='{cls}'></td>")
            S.append("</tr>")
        S.append("</tbody></table></section>")
    doc = f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>Gantt</title><style>{css}</style></head><body>{''.join(S)}</body></html>"
    tmp = pathlib.Path(tempfile.mkdtemp()) / "gantt.html"; tmp.write_text(doc, encoding="utf-8")
    print("HTML temporal del Gantt:", tmp)
    if ruta.exists(): ruta.unlink()
    nav = next((x for x in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Google\Chrome\Application\chrome.exe"] if pathlib.Path(x).exists()), None)
    if not nav: print("AVISO: no hay Edge ni Chrome; se omitió el PDF de la Gantt"); return
    pr = subprocess.Popen([nav, "--headless=new", "--disable-gpu", f"--user-data-dir={tempfile.mkdtemp()}", "--no-pdf-header-footer", f"--print-to-pdf={ruta}", tmp.as_uri()], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    ult, est = -1, 0
    for _ in range(120):
        time.sleep(1); tam = ruta.stat().st_size if ruta.exists() else 0
        est = est + 1 if (tam > 0 and tam == ult) else 0; ult = tam
        if est >= 2: break
    if pr.poll() is None: pr.kill()


def generar(ts, cfg, hoy, prefijo, base_dir, resumen):
    pre = preparar(ts, cfg, hoy)
    rp = {}
    for p, r in resumen.items():
        rr = dict(r); rr["pct"] = f"{round(100 * r['cerradas_de_esas'] / r['vencen_a_hoy'])} %" if r["vencen_a_hoy"] else "—"; rp[p] = rr
    excel(ts, cfg, hoy, str(base_dir / f"{prefijo}_gantt.xlsx"), pre)
    pdf(ts, cfg, hoy, base_dir / f"{prefijo}_gantt.pdf", pre, rp)

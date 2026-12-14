"""Contraste del plan de las 70 vistas contra la capacidad real (jornada, restricciones y trabajo extra de Ignacio).
Lee las tareas de ClickUp de la daily (planes/dailys/AAAA-MM-DD_tareas.csv, solo lectura) y reprograma cada paso respetando:
 - horas disponibles por día de planes/plan_vistas/config.json (lunes 7 h, martes y jueves 4,33 h, miércoles 8,33 h, viernes 5,5 h, medios días 3 h, feriados 0),
 - horas perdidas por persona y día (parámetro PERDIDAS),
 - cada paso empieza no antes de su fecha de ClickUp (no se adelanta) ni antes de 1 día hábil después de terminar el paso anterior de la misma vista.
Esfuerzos por paso (horas): SUPUESTOS, por verificar con el equipo. No modifica ClickUp.
Uso: python -X utf8 herramientas/plan_vistas_capacidad.py CSV_TAREAS SALIDA_XLSX [escenario]   (escenario: base | ig_extra)"""
import csv, re, sys, json, datetime as dt, collections
import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

csv_ruta, salida = sys.argv[1], sys.argv[2]
escenario = sys.argv[3] if len(sys.argv) > 3 else "base"
cfg = json.load(open("planes/plan_vistas/config.json", encoding="utf-8"))
HD = cfg["jornada"]["horas_por_dia"]
NOM = ["lunes", "martes", "miercoles", "jueves", "viernes"]
FER = {dt.date.fromisoformat(k) for k in cfg["feriados"]}
MED = {dt.date.fromisoformat(k) for k in cfg["medios_dias"]}
HOY = dt.date(2026, 12, 14)
# horas perdidas (persona -> fecha -> horas)
PERD = collections.defaultdict(dict)
for p in ("Victor Araneda", "Ignacio Marín", "Karina Oportus", "Belén Zelada", "Patricio Alarcón"):
    PERD[p][HOY] = 2.0  # hoy se pierden 2 h por una actividad
# trabajo extra de Ignacio: ~1 día (lunes 14 y martes 15 completos); escenario ig_extra: + miércoles 16 hasta mediodía (~1,5 días)
PERD["Ignacio Marín"][dt.date(2026, 12, 14)] = 99
PERD["Ignacio Marín"][dt.date(2026, 12, 15)] = 99
if escenario == "ig_extra": PERD["Ignacio Marín"][dt.date(2026, 12, 16)] = 4.2
# Ajustes del 14-dic (Victor): QA DEV hasta 1 día; el depósito SFTP es solo la solicitud (esperar a Ingeniería);
# construir depende de la complejidad del producto y de si el sistema fue explorado antes (SUPUESTOS por vista, por verificar con cada analista)
HD = dict(HD)  # viernes: 5,5 h (jornada oficial; Victor, 14-dic)
QA_DEV_H = float(os.environ.get("QA_DEV_H", "7"))   # QA DEV: hasta 1 día (7 h) en el peor caso; típico más corto
VICTOR_P = os.environ.get("VICTOR_P") == "1"       # Victor pide los 3 pasos a PROD de Proyectos en lugar de Ignacio
EF = {"Construir": 7.0, "Corregir": 4.0, "QA DEV": QA_DEV_H, "Paso a PROD": 0.5, "QA PROD": 1.0, "Depositar en SFTP": 0.25,
      "Build": 7.0, "Documentación": 3.0}
EF_VISTA = {("Construir", "cubo_proyectos_divulgacion_pa"): 7.0,   # Proyectos ya explorado y construido: 1 día
            ("Construir", "cubo_persona_pa"): 7.0,                  # Personas ya explorado: 1 día
            ("Corregir", "cubo_contrato_pa"): 4.0, ("Corregir", "cubo_grado_academico_uc_pa"): 4.0}  # corrección de algo ya construido
EF_ID = {"1k59w4vf3gc": 14.0}   # Build de Publicación académica: sistema nuevo, 2 días
ORDEN = {"Construir": 0, "Corregir": 0, "QA DEV": 1, "Paso a PROD": 2, "QA PROD": 3, "Depositar en SFTP": 4}

def horas(d, p):
    if d.weekday() > 4 or d in FER: return 0.0
    h = HD["medio_dia"] if d in MED else HD[NOM[d.weekday()]]
    return max(0.0, h - PERD[p].get(d, 0.0))

def sig_habil(d):
    d += dt.timedelta(days=1)
    while d.weekday() > 4 or d in FER: d += dt.timedelta(days=1)
    return d

rows = list(csv.DictReader(open(csv_ruta, encoding="utf-8-sig"), delimiter=";"))
tareas = []
for r in rows:
    if r["id"] in cfg["excluir_ids"]["ids"]: continue
    if not r["vencimiento"] or r["estado"] in ("entregada", "complete", "completada"): continue
    m = re.match(r"(.+?) — (cubo_.+)$", r["nombre"])
    paso = m.group(1) if m else r["nombre"].strip()
    if paso not in EF: continue
    vista = m.group(2) if m else r["lista"].split(" (")[0] + ": " + r["nombre"].strip() + " [" + r["id"] + "]"
    if VICTOR_P and paso == "Paso a PROD" and re.match(r"cubo_proyectos_(nacionales|internacionales|internos)_pa$", vista): r = dict(r, persona="Victor Araneda")
    if paso == "QA DEV" and vista in set(os.environ.get("PAT_QADEV", "").split(",")): r = dict(r, persona="Patricio Alarcón")   # QA DEV que pasaría a Patricio (propuesta)
    f = max(dt.date.fromisoformat(r["vencimiento"]), HOY)
    tareas.append(dict(persona=r["persona"], paso=paso, vista=vista, fecha=dt.date.fromisoformat(r["vencimiento"]), ini=f, ef=EF_ID.get(r["id"], EF_VISTA.get((paso, vista), EF[paso])), url=r["url"], id=r["id"]))
tareas.sort(key=lambda t: (t["ini"], ORDEN.get(t["paso"], 1), t["vista"]))
uso = collections.defaultdict(float)  # (persona, fecha) -> horas usadas
fin_vista = {}
for t in tareas:
    desde = t["ini"]
    if t["vista"] in fin_vista and t["paso"] in ORDEN: desde = max(desde, sig_habil(fin_vista[t["vista"]]))
    d, falta = desde, t["ef"]
    while d.weekday() > 4 or horas(d, t["persona"]) - uso[(t["persona"], d)] <= 1e-9: d += dt.timedelta(days=1)
    while True:
        libre = horas(d, t["persona"]) - uso[(t["persona"], d)]
        if libre <= 1e-9:
            d += dt.timedelta(days=1); continue
        usa = min(libre, falta); uso[(t["persona"], d)] += usa; falta -= usa
        if falta <= 1e-9: break
        d += dt.timedelta(days=1)
    t["nueva"] = d
    if t["paso"] in ORDEN: fin_vista[t["vista"]] = d
    t["atraso"] = sum(1 for k in range((d - t["fecha"]).days) if (t["fecha"] + dt.timedelta(days=k + 1)).weekday() < 5 and (t["fecha"] + dt.timedelta(days=k + 1)) not in FER) if d > t["fecha"] else 0

wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Resumen"
atras = [t for t in tareas if t["atraso"] > 0 and t["fecha"] >= HOY]
ws.append([f"Contraste con la capacidad real · escenario {escenario} · corte {HOY}"]); ws["A1"].font = Font(bold=True, size=12)
ws.append(["Supuestos: esfuerzo por paso (h) = " + ", ".join(f"{k} {v}" for k, v in EF.items()) + "; Build de Publicación académica 14 h. Hoy -2 h para todos. Ignacio sin disponibilidad lunes 14 y martes 15" + (" y -4,2 h el miércoles 16" if escenario == "ig_extra" else "") + ". Martes y jueves ya vienen con 4,33 h."])
ws.append([])
ws.append(["Persona", "Pasos pendientes con fecha", "Pasos que se corren", "Atraso máximo (días hábiles)"])
for c in ws[4]: c.font = Font(bold=True)
for p in ("Victor Araneda", "Ignacio Marín", "Karina Oportus", "Belén Zelada", "Patricio Alarcón"):
    ts = [t for t in tareas if t["persona"] == p]; a = [t for t in ts if t["atraso"] > 0 and t["fecha"] >= HOY]
    ws.append([p, len(ts), len(a), max([t["atraso"] for t in a], default=0)])
ws2 = wb.create_sheet("Pasos")
ws2.append(["Persona", "Vista o tarea", "Paso", "Fecha ClickUp", "Fecha con capacidad", "Atraso (días hábiles)", "Enlace"])
for c in ws2[1]: c.font = Font(bold=True)
for t in sorted(tareas, key=lambda t: (t["vista"], ORDEN.get(t["paso"], 1))):
    ws2.append([t["persona"], t["vista"], t["paso"], t["fecha"], t["nueva"], t["atraso"], t["url"]])
    if t["atraso"] > 0 and t["fecha"] >= HOY:
        for c in ws2[ws2.max_row]: c.fill = PatternFill("solid", fgColor="FCE4D6")
ws3 = wb.create_sheet("Carga por día")
dias = []; d = HOY
while d <= dt.date(2026, 12, 31):
    if d.weekday() < 5 and d not in FER: dias.append(d)
    d += dt.timedelta(days=1)
ws3.append(["Persona (horas usadas / disponibles)"] + [x.strftime("%d-%m") for x in dias])
for c in ws3[1]: c.font = Font(bold=True)
for p in ("Victor Araneda", "Ignacio Marín", "Karina Oportus", "Belén Zelada", "Patricio Alarcón"):
    ws3.append([p] + [f"{uso[(p, x)]:.1f} / {horas(x, p):.1f}" for x in dias])
for w in (ws, ws2, ws3):
    for col in w.columns: w.column_dimensions[col[0].column_letter].width = 22
ws2.column_dimensions["B"].width = 55; ws2.column_dimensions["G"].width = 40
wb.save(salida)
print("pasos", len(tareas), "corridos", len(atras))
for t in sorted(atras, key=lambda t: (-t["atraso"], t["vista"])): print(t["persona"][:8], t["paso"][:12], t["vista"][-42:], t["fecha"], "->", t["nueva"], t["atraso"])

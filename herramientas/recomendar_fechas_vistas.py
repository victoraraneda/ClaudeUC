"""Recomienda fechas por vista según el progreso real (estado de ClickUp) cuando la fecha actual no calza con la secuencia de pasos.
No modifica ClickUp ni la línea base. Entrada: planes/plan_vistas/AAAA-MM-DD_cumplimiento.xlsx (hoja Detalle) y config.json (feriados y medios días).
Secuencia por vista: Construir o Corregir -> QA DEV -> Paso a PROD -> QA PROD -> Depositar en SFTP.
Holguras (días hábiles): Construir/Corregir -> QA DEV 1; QA DEV -> Paso a PROD 1; Paso a PROD -> QA PROD 2 (Ingeniería hace el paso a producción en 1 o 2 días, según el correo del Coordinador); QA PROD -> Depositar 2 (Ingeniería deposita en 1 o 2 días).
Un paso pendiente «no calza» si su fecha actual es anterior al día hábil siguiente al paso anterior (cerrado: su fecha de cierre; pendiente: su fecha recomendada) o ya pasó; se recomienda entonces la fecha con la holgura indicada. Es «justa» si cumple 1 día hábil pero no los 2 de Ingeniería.
Uso: python -X utf8 herramientas/recomendar_fechas_vistas.py --hoy AAAA-MM-DD"""
import argparse, datetime as dt, json, pathlib
import pandas as pd
from openpyxl.styles import Font, PatternFill

ORDEN = ["Construir/Corregir", "QA DEV", "Paso a PROD", "QA PROD", "Depositar en SFTP"]
HOLG = {"QA DEV": 1, "Paso a PROD": 1, "QA PROD": 2, "Depositar en SFTP": 2}
D = dt.date.fromisoformat

ap = argparse.ArgumentParser(); ap.add_argument("--hoy", required=True); a = ap.parse_args()
hoy = D(a.hoy); raiz = pathlib.Path(__file__).resolve().parent.parent
cfg = json.load(open(raiz / "planes" / "plan_vistas" / "config.json", encoding="utf-8"))
libres = {D(k) for k in cfg["feriados"]}
def habil(d): return d.weekday() < 5 and d not in libres
def sumar(d, n):
    while n > 0:
        d += dt.timedelta(days=1)
        if habil(d): n -= 1
    return d
def siguiente_habil(d):
    while not habil(d): d += dt.timedelta(days=1)
    return d

x = pd.read_excel(raiz / "planes" / "plan_vistas" / f"{hoy}_cumplimiento.xlsx", sheet_name="Detalle")
x = x[x["Tipo"] == "Vistas"].copy()
x["paso_n"] = x["Paso"].replace({"Construir": "Construir/Corregir", "Corregir": "Construir/Corregir"})
filas = []
for vista, g in x.groupby("Vista"):
    prev = None  # fecha de término del paso anterior (cierre real o recomendada)
    for paso in ORDEN:
        s = g[g.paso_n == paso]
        if s.empty: continue
        r = s.iloc[0]; cerrada = str(r["Estado en ClickUp"]) in ("complete", "completada", "entregada", "completadas") or pd.notna(r["Cerrada el"])
        actual = pd.Timestamp(r["Fecha actual"]).date()
        if cerrada:
            fin = pd.Timestamp(r["Cerrada el"]).date() if pd.notna(r["Cerrada el"]) else actual
            filas.append([vista, paso, r["Persona"], "cerrada", actual, fin, "", "", r["Enlace"]]); prev = fin; continue
        if prev is None:
            conflicto = actual < hoy; reco = siguiente_habil(hoy) if conflicto else actual; obs = "No calza: la fecha ya pasó" if conflicto else ""
        else:
            minima = sumar(prev, 1)                       # no puede ser antes del día hábil siguiente al paso anterior
            conflicto = actual < max(minima, hoy)
            if conflicto: reco = max(sumar(prev, HOLG.get(paso, 1)), siguiente_habil(hoy)); obs = "No calza: la fecha actual es anterior a lo posible dado el avance del paso anterior"
            else:
                reco = actual; obs = ""
                if paso in ("QA PROD", "Depositar en SFTP") and actual < sumar(prev, 2): obs = "Justa: 1 día de Ingeniería, sin margen para el 2.º día"
        no_calza = obs.startswith("No calza")
        filas.append([vista, paso, r["Persona"], "pendiente", actual, "", reco, obs, r["Enlace"]])
        prev = reco
R = pd.DataFrame(filas, columns=["Vista", "Paso", "Responsable", "Estado", "Fecha actual (ClickUp)", "Cerrada el", "Fecha recomendada", "Observación", "Enlace"])
R["Cambia"] = R.apply(lambda w: "sí" if w.Estado == "pendiente" and w["Fecha recomendada"] != "" and w["Fecha recomendada"] != w["Fecha actual (ClickUp)"] else "", axis=1)
out = raiz / "planes" / "plan_vistas" / f"{hoy}_recomendacion_de_fechas.xlsx"
cambios = R[R.Cambia == "sí"]
justas = R[R.Observación.str.startswith("Justa")]
resumen = [["Fecha de corte", str(hoy)], ["Vistas con pasos en el plan", R.Vista.nunique()], ["Pasos pendientes", int((R.Estado == "pendiente").sum())],
           ["Pasos cuya fecha actual no calza (se recomienda moverla)", len(cambios)], ["Vistas con al menos un paso que no calza", cambios.Vista.nunique()], ["Pasos con fecha justa (sin margen de Ingeniería)", len(justas)],
           ["Regla", "Construir/Corregir→QA DEV 1 día; QA DEV→Paso a PROD 1; Paso a PROD→QA PROD 2; QA PROD→Depositar 2 (días hábiles; 24, 25-dic y 1-ene libres)"],
           ["Nota", "No se modifica ClickUp ni la línea base: son recomendaciones para la reunión"]]
with pd.ExcelWriter(out, engine="openpyxl") as w:
    pd.DataFrame(resumen, columns=["Dato", "Valor"]).to_excel(w, sheet_name="Resumen", index=False)
    cambios.to_excel(w, sheet_name="Fechas a mover", index=False)
    R.to_excel(w, sheet_name="Todas las vistas", index=False)
    for sh in w.book.worksheets:
        for c in sh[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3864")
        for i, col in enumerate(sh.columns, 1): sh.column_dimensions[chr(64 + i)].width = min(60, max(14, max(len(str(c.value or "")) for c in list(col)[:100]) + 2))
        sh.freeze_panes = "A2"
print(pd.DataFrame(resumen).to_string(header=False, index=False))
cv = cambios.groupby("Vista").size().sort_values(ascending=False)
print("\nVistas con pasos que no calzan:", len(cv)); print(cambios[["Vista", "Paso", "Responsable", "Fecha actual (ClickUp)", "Fecha recomendada", "Observación"]].to_string(index=False)[:6000])
print("\nJustas:", len(justas))

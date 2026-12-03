"""Arma el Excel con el estado de las tareas abiertas de las cinco personas que sigue la daily y imprime el bloque de resumen en Markdown.
Entrada: el CSV que deja el paso 2c de la skill resumen-daily (separador «;», columnas persona;id;nombre;lista;estado;prioridad;vencimiento;actualizada;etiquetas;url; la columna prioridad es opcional para archivos antiguos).
Uso: python herramientas/daily_tareas_xlsx.py --csv planes/dailys/AAAA-MM-DD_tareas.csv --hoy AAAA-MM-DD --horizonte AAAA-MM-DD [--previo planes/dailys/AAAA-MM-DD_tareas.csv]
Salida: planes/dailys/AAAA-MM-DD_tareas.xlsx (hojas Resumen, Próximos plazos, Cambios, y una por persona). Sin datos personales: solo nombres de tareas y del equipo."""
import argparse, csv, datetime as dt, os, sys
from collections import Counter, defaultdict
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

PERSONAS = ["Victor Araneda", "Ignacio Marín", "Karina Oportus", "Belén Zelada", "Patricio Alarcón"]
PRIO = ["Urgente", "Alta", "Normal", "Baja", "Sin prioridad"]
ORD_PRIO = {p: i for i, p in enumerate(PRIO)}
AZ = "1F3864"; ROJO = "FCE4D6"; AMA = "FFF2CC"
hf = Font(bold=True, color="FFFFFF"); hfill = PatternFill("solid", fgColor=AZ)
thin = Side(style="thin", color="BFBFBF"); bd = Border(left=thin, right=thin, top=thin, bottom=thin)


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f, delimiter=";"))
    for r in filas:
        r["prioridad"] = (r.get("prioridad") or "Sin prioridad").strip() or "Sin prioridad"
    return filas


def fecha(s):
    try:
        return dt.date.fromisoformat(s[:10]) if s else None
    except ValueError:
        return None


def head(ws, vals, fila=1):
    for i, v in enumerate(vals, 1):
        c = ws.cell(fila, i, v); c.font = hf; c.fill = hfill
        c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = bd


def ajustar(ws, anchos):
    for i, w in enumerate(anchos, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for fila in ws.iter_rows(min_row=2):
        for c in fila:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(ws.max_column)}{ws.max_row}"


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True); ap.add_argument("--hoy", required=True); ap.add_argument("--horizonte", required=True)
    ap.add_argument("--previo"); a = ap.parse_args()
    hoy, hor = dt.date.fromisoformat(a.hoy), dt.date.fromisoformat(a.horizonte)
    filas = leer(a.csv)
    por = defaultdict(list)
    for r in filas:
        por[r["persona"]].append(r)
    previo = {(r["persona"], r["id"]): r for r in leer(a.previo)} if a.previo and os.path.exists(a.previo) else None
    actual = {(r["persona"], r["id"]): r for r in filas}

    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Resumen"
    head(ws, ["Persona", "Abiertas", "Urgente", "Alta", "Normal", "Baja", "Sin prioridad", "Vencen hoy", f"Vencen hasta {hor:%d-%m}", "Vencidas", "Sin fecha", "Actualizadas hoy", "Estancadas (+60 días)", "Por estado"])
    md = ["| Persona | Abiertas | Urgente | Alta | Normal | Baja | Sin prioridad | Vencen hoy | Hasta el %s | Vencidas | Actualizadas hoy | Estancadas | Por estado |" % hor.strftime("%d-%m"), "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for p in PERSONAS:
        t = por.get(p, [])
        n_hoy = sum(1 for r in t if fecha(r["vencimiento"]) == hoy)
        n_hor = sum(1 for r in t if fecha(r["vencimiento"]) and hoy <= fecha(r["vencimiento"]) <= hor)
        n_venc = sum(1 for r in t if fecha(r["vencimiento"]) and fecha(r["vencimiento"]) < hoy)
        n_sin = sum(1 for r in t if not fecha(r["vencimiento"]))
        n_act = sum(1 for r in t if fecha(r["actualizada"]) == hoy)
        n_est = sum(1 for r in t if fecha(r["actualizada"]) and (hoy - fecha(r["actualizada"])).days > 60)
        est = Counter(r["estado"] for r in t)
        txt = ", ".join(f"{k} {v}" for k, v in est.most_common())
        cp = Counter(r["prioridad"] for r in t)
        pr = [cp.get(x, 0) for x in PRIO]
        ws.append([p, len(t)] + pr + [n_hoy, n_hor, n_venc, n_sin, n_act, n_est, txt])
        md.append(f"| {p} | {len(t)} | " + " | ".join(map(str, pr)) + f" | {n_hoy} | {n_hor} | {n_venc} | {n_act} | {n_est} | {txt} |")
    tot = len(filas)
    ws.append(["Total", tot]); md.append(f"| **Total** | **{tot}** | | | | | | |")
    ajustar(ws, [20, 10, 9, 8, 9, 8, 13, 11, 16, 10, 10, 16, 18, 90])

    wp = wb.create_sheet("Próximos plazos"); head(wp, ["Persona", "Tarea", "Lista", "Estado", "Prioridad", "Vencimiento", "Actualizada", "Etiquetas", "Enlace"])
    prox = sorted([r for r in filas if fecha(r["vencimiento"]) and fecha(r["vencimiento"]) <= hor], key=lambda r: (r["vencimiento"], ORD_PRIO.get(r["prioridad"], 9), r["persona"]))
    for r in prox:
        wp.append([r["persona"], r["nombre"], r["lista"], r["estado"], r["prioridad"], fecha(r["vencimiento"]), r["actualizada"], r["etiquetas"], r["url"]])
        fila = wp.max_row; wp.cell(fila, 6).number_format = "DD-MM-YYYY"
        if fecha(r["vencimiento"]) < hoy:
            for c in range(1, 10): wp.cell(fila, c).fill = PatternFill("solid", fgColor=ROJO)
        elif fecha(r["vencimiento"]) == hoy:
            for c in range(1, 10): wp.cell(fila, c).fill = PatternFill("solid", fgColor=AMA)
    ajustar(wp, [18, 70, 28, 14, 13, 13, 17, 18, 40])

    wc = wb.create_sheet("Cambios"); head(wc, ["Qué", "Persona", "Tarea", "Lista", "Estado (antes → ahora)", "Vencimiento (antes → ahora)"])
    nuevas = cerradas = movidas = 0
    if previo is None:
        wc.append(["Sin archivo del día hábil anterior: hoy es la línea base", "", "", "", "", ""])
    else:
        for k, r in actual.items():
            if k not in previo:
                wc.append(["Nueva o reasignada", r["persona"], r["nombre"], r["lista"], r["estado"], r["vencimiento"]]); nuevas += 1
            else:
                p0 = previo[k]
                if p0["estado"] != r["estado"] or p0["vencimiento"] != r["vencimiento"]:
                    wc.append(["Cambió", r["persona"], r["nombre"], r["lista"], f'{p0["estado"]} → {r["estado"]}', f'{p0["vencimiento"] or "sin fecha"} → {r["vencimiento"] or "sin fecha"}']); movidas += 1
        for k, r in previo.items():
            if k not in actual:
                wc.append(["Ya no está abierta (cerrada o reasignada)", r["persona"], r["nombre"], r["lista"], r["estado"], r["vencimiento"]]); cerradas += 1
    ajustar(wc, [34, 18, 70, 28, 28, 28])

    for p in PERSONAS:
        wsp = wb.create_sheet(p.split()[0]); head(wsp, ["Prioridad", "Tarea", "Lista", "Estado", "Vencimiento", "Actualizada", "Etiquetas", "Enlace"])
        for r in sorted(por.get(p, []), key=lambda r: (ORD_PRIO.get(r["prioridad"], 9), r["vencimiento"] or "9999", r["lista"], r["nombre"])):
            wsp.append([r["prioridad"], r["nombre"], r["lista"], r["estado"], fecha(r["vencimiento"]), r["actualizada"], r["etiquetas"], r["url"]])
            wsp.cell(wsp.max_row, 5).number_format = "DD-MM-YYYY"
        ajustar(wsp, [13, 72, 30, 14, 13, 17, 18, 42])

    salida = os.path.splitext(a.csv)[0] + ".xlsx"
    wb.save(salida)
    print(f"EXCEL: {salida} | filas: {tot} | próximos plazos: {len(prox)} | cambios: nuevas {nuevas}, cambiadas {movidas}, ya no abiertas {cerradas}")
    print("\n".join(md))


if __name__ == "__main__":
    main()

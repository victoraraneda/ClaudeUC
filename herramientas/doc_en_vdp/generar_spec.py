"""Genera el JSON de SPEC_APROBADA (ficha + columnas + hash) desde los CSV del manual UC (productos.csv y columnas.csv).

Uso: python -I generar_spec.py --productos productos.csv --columnas columnas.csv --objeto <tabla> --salida spec.json
Aplica las mismas normalizaciones del flujo documentar.py (snake_case en vocabularios). Sin datos de filas: solo texto de la spec.
En el diseño final este JSON se genera desde la tarea de ClickUp cuando Gobierno aprueba la versión (P-32, ajuste 1).
"""
import argparse, csv, hashlib, json, re, sys, unicodedata


def snake(s):
    s = unicodedata.normalize("NFD", str(s).replace("_", " "))
    return "_".join("".join(c for c in s if unicodedata.category(c) != "Mn").casefold().split())


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--productos", default=""); ap.add_argument("--columnas", default="")
    ap.add_argument("--objeto", default=""); ap.add_argument("--salida", required=True)
    ap.add_argument("--desde-markdown", default="", help="markdown_description de la tarea ClickUp (modo recomendado)")
    ap.add_argument("--miembros", default="", help="JSON {nombre: correo} para resolver responsable_tecnico")
    ap.add_argument("--task-url", default="")
    a = ap.parse_args()
    if a.desde_markdown:   # mismo parser que usa el nodo del VDP: la spec aprobada y la leída en vivo son comparables (mismo hash)
        import pathlib
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # python -I no incluye la carpeta del script
        import lector_clickup as L
        miembros = json.load(open(a.miembros, encoding="utf-8")) if a.miembros else {}
        spec = L.parsear_spec(pathlib.Path(a.desde_markdown).read_text(encoding="utf-8"), miembros, a.task_url)
        open(a.salida, "w", encoding="utf-8").write(json.dumps(spec, ensure_ascii=False, indent=1))
        print(f"spec escrita en {a.salida}: {len(spec['columnas'])} columnas, hash {spec['hash']}")
        return
    p = [r for r in leer(a.productos) if r["objeto"] == a.objeto][-1]
    ficha = {k: (p.get(k) or "").strip() for k in ("descripcion", "objetivo", "granularidad", "detalle_fuentes", "dominio", "subdominio", "data_owner",
                                                    "data_steward_producto", "data_steward_origen", "responsable_tecnico", "clasificacion_producto",
                                                    "origen_descripcion", "tarea_origen")}
    for k in ("dominio", "clasificacion_producto", "origen_descripcion"):
        if ficha[k]:
            ficha[k] = snake(ficha[k])
    cols = {}
    for r in leer(a.columnas):
        if r["objeto"] == a.objeto:
            cols[r["columna"]] = {"descripcion": (r["descripcion"] or "").strip(), "sensibilidad_dato": snake(r["sensibilidad_dato"]),
                                  "origen_descripcion": snake(r["origen_descripcion"])}
    spec = {"ficha": ficha, "columnas": cols}
    spec["hash"] = hashlib.sha256(json.dumps({"ficha": ficha, "columnas": cols}, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]
    open(a.salida, "w", encoding="utf-8").write(json.dumps(spec, ensure_ascii=False, indent=1))
    print(f"spec escrita en {a.salida}: {len(cols)} columnas, hash {spec['hash']}")


if __name__ == "__main__":
    main()

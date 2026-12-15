"""
Prueba el parser contra un ejemplo REAL descargado desde ClickUp (no un
formato inventado): tarea 86b8u1d43 "Diplomado en docencia universitaria UC",
lista "Productos base" del space "Gobierno de Datos v1".

Ejecutar con:  python3 tests/test_campos_parser_real_sample.py
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from campos_parser import parse_producto_task  # noqa: E402

SAMPLE_PATH = pathlib.Path(__file__).resolve().parent / "sample_task_86b8u1d43.md"


def main():
    markdown = SAMPLE_PATH.read_text(encoding="utf-8")
    producto, columnas = parse_producto_task(markdown, clickup_task_name="Diplomado en docencia universitaria UC")

    print("=== PRODUCTO ===")
    print(json.dumps(producto.__dict__, ensure_ascii=False, indent=2))

    print(f"\n=== COLUMNAS ({len(columnas)}) ===")
    for c in columnas:
        print(json.dumps(c.__dict__, ensure_ascii=False))

    # -- aserciones mínimas de sanidad --
    assert producto is not None, "No se pudo extraer el producto (nombre_tabla None)"
    assert producto.nombre_tabla == "gold_dev.academico.diplomado_docencia_uc", producto.nombre_tabla
    assert producto.definicion and "Diplomado en Docencia Universitaria UC" in producto.definicion
    assert "confidencial" in producto.tags

    nombres_columna = {c.nombre_columna for c in columnas}
    for esperado in ["rut_academico", "dv_academico", "diplomado_completado", "porcentaje_avance"]:
        assert esperado in nombres_columna, f"falta columna esperada: {esperado}"

    rut = next(c for c in columnas if c.nombre_columna == "rut_academico")
    assert "pk" in [t.lower() for t in rut.tags], f"rut_academico debería tener tag PK, tags={rut.tags}"

    print("\nOK: todas las aserciones pasaron.")


if __name__ == "__main__":
    main()

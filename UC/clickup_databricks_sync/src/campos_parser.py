"""
campos_parser.py
=================
Parsea la plantilla estándar de "Producto base" de ClickUp (Plantilla v1.0 - DDC)
a partir del campo `markdown_description` de una tarea, y produce:

  - un registro de "producto" (nivel tabla) compatible con
    gold_dev.gobernanza.productos
  - una lista de registros de "columna" compatibles con
    gold_dev.gobernanza.columnas

Este parser fue construido y probado contra un ejemplo real de la plantilla
(tarea "Diplomado en docencia universitaria UC", ClickUp task 86b8u1d43), no
contra un formato hipotético. La plantilla real tiene esta estructura relevante:

  ## Introducción
  1. Nombre del producto: <slug>
  ...

  🏷️ **Identificación del producto**
  | Atributo | Valor |
  | Nombre del producto | ... |
  | Nombre técnico (tabla Gold) | gold_dev.<schema>.<tabla> y gold_prod.<schema>.<tabla> |
  | Dominio de datos | ... |
  | Data Owner | ... |

  🎯 **Objetivo del producto**
  <párrafo libre>                      -> definicion del producto

  📐 **Especificación del modelo de datos**
  **Llaves e identificadores**
  | Campo | Tipo | Descripción | ¿Es PK? |
  ...
  **Campos requeridos (mínimo esperado)**
  | Campo | Tipo | Descripción | Regla de negocio / transformación |
  ...                                  -> filas de columnas

  📖 **Documentación requerida en Unity Catalog**
  * Tag de clasificación en la tabla: confidencial      -> tags del producto
  * Tags de clasificación por columna: público, interno o confidencial según
    corresponda

Si una tarea no sigue esta plantilla (ej. plantillas antiguas sin tabla de
Campos), las funciones devuelven None / listas vacías en vez de lanzar una
excepción, para que el job de sincronización pueda registrar un
"sin datos estructurados" en gold_dev.gobernanza._sync_errors y seguir con el
resto de las tareas.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Optional


GOLD_DEV_TABLE_RE = re.compile(r"gold_dev\.([A-Za-z0-9_]+)\.([A-Za-z0-9_]+)")


def _unescape_markdown(text: str) -> str:
    """ClickUp escapa guiones bajos y otros caracteres en markdown_description
    (ej. 'gold\\_dev.academico\\_x' -> 'gold_dev.academico_x'). Los quitamos
    antes de aplicar cualquier regex de negocio."""
    if not text:
        return text
    return re.sub(r"\\([_*\[\]()#`>~])", r"\1", text)


def _split_row(line: str) -> list[str]:
    """Divide una fila de tabla markdown '| a | b | c |' en celdas, sin
    quebrarse con '\\|' escapados dentro de una celda."""
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    # split en '|' que no estén precedidos por backslash
    cells = re.split(r"(?<!\\)\|", line)
    return [c.strip().replace("\\|", "|") for c in cells]


def _is_separator_row(cells: list[str]) -> bool:
    return all(re.fullmatch(r":?-{2,}:?", c.strip()) for c in cells if c.strip() != "") or all(
        set(c.strip()) <= {"-", ":"} for c in cells
    )


def find_markdown_tables(text: str) -> list[list[list[str]]]:
    """Encuentra todas las tablas markdown (estilo GFM) en el texto y las
    devuelve como lista de tablas, cada tabla como lista de filas, cada fila
    como lista de celdas (sin la fila separadora '---')."""
    lines = text.splitlines()
    tables: list[list[list[str]]] = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if line.strip().startswith("|") and i + 1 < n:
            header_cells = _split_row(line)
            sep_cells = _split_row(lines[i + 1]) if lines[i + 1].strip().startswith("|") else []
            if sep_cells and _is_separator_row(sep_cells):
                rows = [header_cells]
                j = i + 2
                while j < n and lines[j].strip().startswith("|"):
                    rows.append(_split_row(lines[j]))
                    j += 1
                tables.append(rows)
                i = j
                continue
        i += 1
    return tables


def _find_heading_context(text: str, table_start_idx: int) -> str:
    """Devuelve el texto en negrita/heading más cercano ANTES de la posición
    dada, usado como 'título' de la tabla (ej. '**Campos requeridos**')."""
    preceding = text[:table_start_idx]
    matches = re.findall(r"(?:^#{1,6}\s*.+$|^\*\*.+?\*\*$)", preceding, re.MULTILINE)
    return matches[-1] if matches else ""


@dataclass
class ProductoRecord:
    nombre_tabla: Optional[str]
    definicion: Optional[str]
    tags: list[str] = field(default_factory=list)
    dominio_datos: Optional[str] = None
    nombre_producto_clickup: Optional[str] = None


@dataclass
class ColumnaRecord:
    nombre_columna: str
    definicion: Optional[str]
    tags: list[str] = field(default_factory=list)


def extract_gold_dev_table_name(markdown_description: str) -> Optional[str]:
    """Extrae el nombre completo gold_dev.<schema>.<tabla> desde la sección
    de Identificación del producto, o como fallback desde cualquier parte del
    documento. Devuelve None si no se encuentra (ej. tarea aún no llegó a la
    etapa 'spec gold' o usa la plantilla antigua)."""
    text = _unescape_markdown(markdown_description or "")
    match = GOLD_DEV_TABLE_RE.search(text)
    if not match:
        return None
    schema, tabla = match.group(1), match.group(2)
    return f"gold_dev.{schema}.{tabla}"


def extract_identificacion(markdown_description: str) -> dict:
    """Parsea la tabla '🏷️ Identificación del producto' (Atributo | Valor)."""
    text = _unescape_markdown(markdown_description or "")
    result = {"nombre_producto": None, "dominio_datos": None, "data_owner": None}
    for table in find_markdown_tables(text):
        header = [c.lower() for c in table[0]]
        if "atributo" in header and "valor" in header:
            for row in table[1:]:
                if len(row) < 2:
                    continue
                key, value = row[0].strip().lower(), row[1].strip()
                if "nombre del producto" in key:
                    result["nombre_producto"] = value
                elif "dominio de datos" in key:
                    result["dominio_datos"] = value
                elif "data owner" in key:
                    result["data_owner"] = value
            break
    return result


def extract_objetivo(markdown_description: str) -> Optional[str]:
    """Extrae el párrafo bajo '🎯 Objetivo del producto', hasta el próximo
    separador '* * *' o el próximo heading."""
    text = _unescape_markdown(markdown_description or "")
    match = re.search(
        r"🎯\s*\*\*Objetivo del producto\*\*\s*\n(.+?)(?=\n\s*\*\s*\*\s*\*|\n#{1,6}\s|\n[A-Za-z0-9📥📐📖🔐📦🏷️]{1,2}\s*\*\*|\Z)",
        text,
        re.DOTALL,
    )
    if not match:
        return None
    return match.group(1).strip() or None


def extract_tabla_tags(markdown_description: str) -> list[str]:
    """Extrae los tags de clasificación de la TABLA desde la sección de
    'Documentación requerida en Unity Catalog' (ej. 'Tag de clasificación en
    la tabla: confidencial')."""
    text = _unescape_markdown(markdown_description or "")
    match = re.search(r"Tag(?:s)? de clasificaci[oó]n en la tabla:?\s*(.+)", text, re.IGNORECASE)
    if not match:
        return []
    raw = match.group(1).strip()
    # corta en el próximo salto de línea / viñeta si el regex se pasó de largo
    raw = raw.splitlines()[0]
    parts = re.split(r"[,;/]| y ", raw)
    return [p.strip().lower() for p in parts if p.strip()]


CAMPOS_TABLE_TITLES = ("campos requeridos", "campos")
LLAVES_TABLE_TITLES = ("llaves e identificadores",)


def extract_columnas(markdown_description: str, tabla_tags_fallback: list[str] | None = None) -> list[ColumnaRecord]:
    """Extrae las filas de la(s) tabla(s) de 'Campos' y 'Llaves e
    identificadores' de la sección de Especificación del modelo de datos, y
    las combina en una lista de ColumnaRecord (una por columna física).

    - Las columnas que aparecen en 'Llaves e identificadores' además reciben
      el tag 'PK'.
    - Si una columna no tiene tag de clasificación propio (no hay columna
      'Clasificación'/'Tag' en la tabla de Campos), se le aplica como
      fallback el tag de clasificación de la tabla completa (documentado en
      README como una decisión explícita, no un valor inventado).
    """
    text = _unescape_markdown(markdown_description or "")
    tabla_tags_fallback = tabla_tags_fallback or []

    columnas: dict[str, ColumnaRecord] = {}
    pk_columns: set[str] = set()

    for table in find_markdown_tables(text):
        header = [c.strip().lower() for c in table[0]]
        if not header or "campo" not in header[0]:
            continue

        idx_campo = 0
        idx_tipo = header.index("tipo") if "tipo" in header else None
        idx_desc = next((i for i, h in enumerate(header) if h.startswith("descripci")), None)
        idx_regla = next((i for i, h in enumerate(header) if "regla" in h or "transformaci" in h), None)
        idx_pk = next((i for i, h in enumerate(header) if "pk" in h), None)
        idx_tag = next((i for i, h in enumerate(header) if "clasificaci" in h or h.strip() == "tag" or "tags" in h), None)

        for row in table[1:]:
            if len(row) <= idx_campo or not row[idx_campo].strip():
                continue
            nombre_columna = row[idx_campo].strip().strip("`")
            if not nombre_columna or nombre_columna.lower() in ("---", ""):
                continue

            descripcion = row[idx_desc].strip() if idx_desc is not None and idx_desc < len(row) else ""
            regla = row[idx_regla].strip() if idx_regla is not None and idx_regla < len(row) else ""
            tipo = row[idx_tipo].strip() if idx_tipo is not None and idx_tipo < len(row) else ""

            definicion_parts = []
            if tipo:
                definicion_parts.append(f"[{tipo}]")
            if descripcion:
                definicion_parts.append(descripcion)
            if regla and regla.lower() not in ("", "-", "n/a"):
                definicion_parts.append(f"(Regla de negocio/transformación: {regla})")
            definicion = " ".join(definicion_parts).strip() or None

            tags: list[str] = []
            if idx_tag is not None and idx_tag < len(row) and row[idx_tag].strip():
                tags = [t.strip().lower() for t in re.split(r"[,;/]", row[idx_tag]) if t.strip()]

            is_pk_here = False
            if idx_pk is not None and idx_pk < len(row):
                is_pk_here = row[idx_pk].strip().lower() in ("si", "sí", "yes", "true", "x")
            if is_pk_here:
                pk_columns.add(nombre_columna)

            existing = columnas.get(nombre_columna)
            if existing is None or (definicion and not existing.definicion):
                columnas[nombre_columna] = ColumnaRecord(
                    nombre_columna=nombre_columna,
                    definicion=definicion or (existing.definicion if existing else None),
                    tags=tags or (existing.tags if existing else []),
                )
            elif tags:
                columnas[nombre_columna].tags = list(set(columnas[nombre_columna].tags) | set(tags))

    for nombre_columna, rec in columnas.items():
        if nombre_columna in pk_columns and "pk" not in [t.lower() for t in rec.tags]:
            rec.tags.append("pk")
        if not rec.tags and tabla_tags_fallback:
            rec.tags = list(tabla_tags_fallback)

    return list(columnas.values())


def parse_producto_task(
    markdown_description: str,
    clickup_task_name: Optional[str] = None,
) -> tuple[Optional[ProductoRecord], list[ColumnaRecord]]:
    """Punto de entrada principal: dado el markdown_description completo de
    una tarea 'producto' de ClickUp, devuelve (producto, columnas).

    Devuelve producto=None si no se pudo determinar el nombre de tabla
    gold_dev (ej. la tarea todavía no llegó a la etapa 'spec gold', o usa la
    plantilla antigua sin este dato) — en ese caso el llamador debe registrar
    esto en _sync_errors y omitir la tarea, NO intentar adivinar el nombre de
    tabla a partir del nombre de la tarea ClickUp.
    """
    nombre_tabla = extract_gold_dev_table_name(markdown_description)
    if not nombre_tabla:
        return None, []

    identificacion = extract_identificacion(markdown_description)
    definicion = extract_objetivo(markdown_description)
    tabla_tags = extract_tabla_tags(markdown_description)
    columnas = extract_columnas(markdown_description, tabla_tags_fallback=tabla_tags)

    producto = ProductoRecord(
        nombre_tabla=nombre_tabla,
        definicion=definicion,
        tags=tabla_tags,
        dominio_datos=identificacion.get("dominio_datos"),
        nombre_producto_clickup=clickup_task_name or identificacion.get("nombre_producto"),
    )
    return producto, columnas

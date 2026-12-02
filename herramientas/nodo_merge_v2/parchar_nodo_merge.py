"""Parcha el nodo python de MERGE incremental (patron COLUMNAS_GOLD) de un .designer.ipynb. VERSION 3 (2026-12-01).

Problema (2026-12-01): el nodo solo AGREGA columnas (ADD COLUMNS) y nunca elimina las que quedaron de versiones anteriores del notebook, asi que en prod
las tablas conservan columnas viejas (Patentes 245, Spin-Offs 130, Acuerdos 126, Secretos 108, Sabaticos 2...). Ademas el MERGE solo actualiza una fila si
cambia la huella: una columna nueva que no entra en la huella no se rellena en las filas existentes.

Que cambia (v3, tras el consejo del 2026-12-01):
  1. Limpieza EXPLICITA y aprobada, no automatica. Tres parametros al inicio del nodo:
       DROP_EXTRA = False              por defecto el nodo NO elimina nada: solo avisa cuantas columnas sobran
       COLUMNAS_A_ELIMINAR = []        lista cerrada de nombres aprobados; una columna que no este aqui NUNCA se elimina (aunque falte en COLUMNAS_GOLD)
       ACTIVAR_COLUMN_MAPPING = False  si la tabla no tiene column mapping, solo se activa (modo name) con True; es un cambio de protocolo que no se deshace
     Para limpiar se publica una version con --limpieza (DROP_EXTRA = True, ACTIVAR_COLUMN_MAPPING = True y la lista aprobada); despues se vuelve a la version base.
  2. Se eliminan TODAS las columnas aprobadas con un solo ALTER TABLE ... DROP COLUMNS (atomico: si falla, no cambia nada).
  3. El MERGE actualiza la fila cuando cambia la huella O CUALQUIER columna de negocio (comparacion null-safe; los arreglos se comparan ordenados).
  4. Nunca elimina una columna de COLUMNAS_GOLD, ni fecha_creacion/fecha_actualizacion: si la lista aprobada las incluye, el nodo falla antes de escribir.

No escribe en Databricks: lee un .designer.ipynb y escribe otro. Idempotente.
Uso base:     python parchar_nodo_merge.py --entrada "<VDP>.designer.ipynb" --salida "<VDP parchado>.designer.ipynb"
Uso limpieza: python parchar_nodo_merge.py --entrada ... --salida ... --limpieza limpieza.json   (json: {"academico.patentes": ["col1", "col2"], ...})
"""
import argparse
import json
import re
import sys

MARCA = "COLUMNAS_A_ELIMINAR"

A_PARAM = ("    DRY_RUN = False   # True = solo calcula y muestra cuantas filas cambiarian, sin escribir nada\n",
           "    DRY_RUN = False   # True = solo calcula y muestra cuantas filas cambiarian, sin escribir nada\n"
           "    DROP_EXTRA = False   # True = elimina de la tabla SOLO las columnas de COLUMNAS_A_ELIMINAR (limpieza aprobada). False = solo avisa cuantas sobran\n"
           "    ACTIVAR_COLUMN_MAPPING = False   # True = si la tabla no tiene column mapping, lo activa (modo name) para poder eliminar. Cambio de protocolo: no se deshace\n"
           "    COLUMNAS_A_ELIMINAR = []   # lista cerrada de nombres aprobados para eliminar; una columna que no este aqui nunca se elimina\n")

A_SOBRAN = ("                spark.sql(ddl)\n\n        if DRY_RUN:\n",
            "                spark.sql(ddl)\n\n"
            "        # ---------------- Columnas sobrantes (de versiones anteriores del notebook) ----------------\n"
            "        # El MERGE solo agrega columnas: una columna que alguna vez se escribio en la tabla queda congelada. Aqui se avisa y, solo con DROP_EXTRA = True,\n"
            "        # se eliminan EXACTAMENTE las columnas de COLUMNAS_A_ELIMINAR (lista aprobada), con un solo ALTER (atomico).\n"
            "        permitidas = set(COLUMNAS_GOLD) | {FC, FA}\n"
            "        actuales = [f.name for f in spark.table(table).schema.fields]\n"
            "        sobran = [c for c in actuales if c not in permitidas]\n"
            "        a_eliminar = [c for c in COLUMNAS_A_ELIMINAR if c in actuales]\n"
            "        protegidas = [c for c in COLUMNAS_A_ELIMINAR if c in permitidas]\n"
            "        if protegidas:\n"
            "            raise ValueError(f\"COLUMNAS_A_ELIMINAR incluye columnas del contrato (COLUMNAS_GOLD o fechas): {protegidas}\")\n"
            "        sin_aprobar = [c for c in sobran if c not in a_eliminar]\n"
            "        if sin_aprobar:\n"
            "            print(f\"[columnas] En {table} sobran {len(sin_aprobar)} columnas fuera de COLUMNAS_GOLD que NO estan aprobadas para eliminar: {sin_aprobar[:8]}{' ...' if len(sin_aprobar) > 8 else ''}\")\n"
            "        if a_eliminar:\n"
            "            if not DROP_EXTRA:\n"
            "                print(f\"[columnas] DROP_EXTRA=False: hay {len(a_eliminar)} columnas aprobadas por eliminar; no se elimina nada\")\n"
            "            elif DRY_RUN:\n"
            "                print(f\"[columnas][DRY_RUN] se eliminarian {len(a_eliminar)} columnas aprobadas\")\n"
            "            else:\n"
            "                props = {r[0]: r[1] for r in spark.sql(f\"SHOW TBLPROPERTIES {table}\").collect()}\n"
            "                if props.get(\"delta.columnMapping.mode\") not in (\"name\", \"id\"):\n"
            "                    if not ACTIVAR_COLUMN_MAPPING:\n"
            "                        raise ValueError(f\"{table} no tiene column mapping y ACTIVAR_COLUMN_MAPPING=False: no se puede eliminar. No se escribio nada.\")\n"
            "                    # Cambio de protocolo (no se deshace); estas tablas ya exigen lector 3 y escritor 7, que lo soportan\n"
            "                    spark.sql(f\"ALTER TABLE {table} SET TBLPROPERTIES ('delta.columnMapping.mode' = 'name')\")\n"
            "                    print(\"[columnas] Se activo delta.columnMapping.mode = name para poder eliminar columnas\")\n"
            "                spark.sql(f\"ALTER TABLE {table} DROP COLUMNS (\" + \", \".join(f\"`{c}`\" for c in a_eliminar) + \")\")\n"
            "                print(f\"[columnas] Eliminadas {len(a_eliminar)} columnas aprobadas: {a_eliminar}\")\n\n"
            "        if DRY_RUN:\n")

A_DRY = ("            g = spark.table(table).select(*keys, F.col(HUELLA).alias(\"_h_gold\"))\n",
         "            from pyspark.sql.types import ArrayType\n"
         "            _arr = {f.name for f in df.schema.fields if isinstance(f.dataType, ArrayType)}\n"
         "            existentes = [c for c in business if c not in keys and c not in (FC, FA) and c in {f.name for f in spark.table(table).schema.fields}]\n"
         "            g = spark.table(table).select(*keys, *[F.col(c).alias(f\"_g_{c}\") for c in existentes])\n")

A_DRY2 = ("            cambiados = (df.join(g, keys, \"inner\")\n"
          "                           .filter(~F.col(HUELLA).eqNullSafe(F.col(\"_h_gold\"))).count())\n",
          "            _dif = None\n"
          "            for c in existentes:\n"
          "                # los arreglos se comparan ordenados: el orden puede variar entre corridas sin que cambie el dato\n"
          "                _a, _b = (F.sort_array(F.col(c)), F.sort_array(F.col(f\"_g_{c}\"))) if c in _arr else (F.col(c), F.col(f\"_g_{c}\"))\n"
          "                _e = ~_a.eqNullSafe(_b)\n"
          "                _dif = _e if _dif is None else (_dif | _e)\n"
          "            cambiados = df.join(g, keys, \"inner\").filter(_dif).count() if _dif is not None else 0\n")

A_ON = ("            on = \" AND \".join(f\"t.`{k}` <=> s.`{k}`\" for k in keys)\n",
        "            on = \" AND \".join(f\"t.`{k}` <=> s.`{k}`\" for k in keys)\n"
        "            # Actualiza si cambia la huella O cualquier columna de negocio (una columna nueva que no entra en la huella tambien se rellena).\n"
        "            # Los arreglos se comparan ordenados: el orden puede variar entre corridas sin que cambie el dato.\n"
        "            from pyspark.sql.types import ArrayType\n"
        "            _arr = {f.name for f in df.schema.fields if isinstance(f.dataType, ArrayType)}\n"
        "            def _dif(c):\n"
        "                return f\"NOT (sort_array(t.`{c}`) <=> sort_array(s.`{c}`))\" if c in _arr else f\"NOT (t.`{c}` <=> s.`{c}`)\"\n"
        "            # fecha_creacion y fecha_actualizacion las pone este nodo: no cuentan como cambio (en Secretos Comerciales vienen en COLUMNAS_GOLD y el VDP las entrega en NULL)\n"
        "            cond_cambio = \" OR \".join([_dif(HUELLA)] + [_dif(c) for c in non_key if c != HUELLA and c not in (FC, FA)])\n")

A_COND = (".whenMatchedUpdate(condition=f\"NOT (t.`{HUELLA}` <=> s.`{HUELLA}`)\", set=upd_cambio)",
          ".whenMatchedUpdate(condition=cond_cambio, set=upd_cambio)")

ANCLAS = [A_PARAM, A_SOBRAN, A_DRY, A_DRY2, A_ON, A_COND]


def tabla_de_celda(src):
    m = re.search(r'table = "([^"]+)"', src)
    if not m:
        return None
    return m.group(1).split(".", 1)[1] if "." in m.group(1) else m.group(1)  # catalogo.esquema.tabla -> esquema.tabla


def aplicar_limpieza(src, columnas):
    """Pone la version de limpieza: DROP_EXTRA = True, ACTIVAR_COLUMN_MAPPING = True y la lista aprobada (en encabezado y codigo generado)."""
    for viejo, nuevo in (("    DROP_EXTRA = False   #", "    DROP_EXTRA = True   #"),
                         ("    ACTIVAR_COLUMN_MAPPING = False   #", "    ACTIVAR_COLUMN_MAPPING = True   #")):
        if src.count(viejo) != 2:
            raise ValueError(f"se esperaba 2 veces {viejo!r} y aparece {src.count(viejo)}")
        src = src.replace(viejo, nuevo)
    viejo = "    COLUMNAS_A_ELIMINAR = []   #"
    if src.count(viejo) != 2:
        raise ValueError("la lista COLUMNAS_A_ELIMINAR no esta vacia o no existe 2 veces")
    lista = "    COLUMNAS_A_ELIMINAR = [\n" + "".join(f"        {json.dumps(c)},\n" for c in columnas) + "    ]   #"
    return src.replace(viejo, lista)


def parchar_celda(src, limpieza=None):
    """Devuelve el texto parchado. `limpieza` = lista de nombres aprobados para eliminar (None = version base). Lanza ValueError si la forma no es la esperada."""
    out = src
    if MARCA not in out:
        for ancla, nuevo in ANCLAS:
            n = out.count(ancla)
            if n != 2:
                raise ValueError(f"ancla esperada 2 veces y aparece {n}: {ancla[:70]!r}")
            out = out.replace(ancla, nuevo)
    if limpieza is not None:
        out = aplicar_limpieza(out, limpieza)
    return out


def es_nodo_merge(src):
    return "whenNotMatchedBySourceDelete" in src and "COLUMNAS_GOLD" in src


def parchar_notebook(nb, limpieza=None):
    """`limpieza`: dict {"esquema.tabla": [columnas]} o None. Devuelve la lista de celdas cambiadas."""
    cambiadas = []
    for i, c in enumerate(nb["cells"]):
        src = "".join(c.get("source", []))
        if es_nodo_merge(src):
            lista = None
            if limpieza is not None:
                clave = tabla_de_celda(src)
                if clave not in limpieza:
                    raise ValueError(f"la tabla {clave} no esta en el archivo de limpieza")
                lista = limpieza[clave]
            nuevo = parchar_celda(src, lista)
            if nuevo != src:
                c["source"] = nuevo.splitlines(keepends=True)
                c["outputs"] = []  # no arrastrar resultados con datos
                c["execution_count"] = None
                cambiadas.append(i)
    return cambiadas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", required=True)
    ap.add_argument("--salida", required=True)
    ap.add_argument("--limpieza", help="json {esquema.tabla: [columnas aprobadas]} para generar la version de limpieza")
    a = ap.parse_args()
    nb = json.load(open(a.entrada, encoding="utf-8"))
    limpieza = json.load(open(a.limpieza, encoding="utf-8")) if a.limpieza else None
    cambiadas = parchar_notebook(nb, limpieza)
    if not cambiadas:
        print("Sin cambios: no hay nodo de MERGE por parchar (o ya esta en la version pedida).")
    json.dump(nb, open(a.salida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Celdas parchadas: {cambiadas}. Salida: {a.salida}")


if __name__ == "__main__":
    sys.exit(main())

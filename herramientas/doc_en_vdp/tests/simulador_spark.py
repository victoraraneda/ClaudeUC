"""Simulador mínimo de `spark` y de la red de ClickUp para probar el bloque sin Databricks."""
import io, json, re, urllib.error, urllib.request


class FakeDF:
    def __init__(self, rows, cb): self.rows, self.cb = rows, cb
    @property
    def write(self): return self
    def mode(self, m): return self
    def saveAsTable(self, t): self.cb(t, self.rows[0] if len(self.rows) == 1 else self.rows)


class Res:
    def __init__(self, rows): self.rows = rows
    def collect(self): return self.rows
    def first(self): return self.rows[0]


class FakeSpark:
    def __init__(self, ignora_tag_col=None, falla_col=None, sin_previo=False):
        self.cols = {"id": "", "nombre": ""}; self.tcom = ""; self.ttags = {}; self.ctags = {}
        self.ignora, self.falla, self.sin_previo = ignora_tag_col, falla_col, sin_previo
        self.tablas, self.ejecutadas = {}, []

    @property
    def avisos(self): return self.tablas.get("gold_dev.g.avisos", [])

    @property
    def previo(self):
        out = []
        for r in self.tablas.get("gold_dev.g.documentacion_previo", []):
            out += r if isinstance(r, list) else [r]
        return out

    def sql(self, s):
        if "information_schema.columns" in s: return Res([(c, v) for c, v in self.cols.items()])
        if "information_schema.tables" in s: return Res([(self.tcom,)])
        if "information_schema.table_tags" in s: return Res(list(self.ttags.items()))
        if "information_schema.column_tags" in s: return Res([(c, t, v) for c, d in self.ctags.items() for t, v in d.items()])
        if "current_user()" in s: return Res([("tester@test",)])
        if s.startswith("CREATE TABLE"):
            if self.sin_previo and "documentacion_previo" in s: raise RuntimeError("sin permiso")
            return Res([])
        self.ejecutadas.append(s)
        for parte in s.split(";\n"):
            self._ejecuta(parte)
        return Res([])

    def _ejecuta(self, s):
        m = re.match(r"COMMENT ON COLUMN `[^`]+`\.`[^`]+`\.`[^`]+`\.`(\w+)` IS (NULL|'(.*)')$", s, re.S)
        if m:
            if m.group(1) == self.falla: raise RuntimeError("fallo simulado")
            self.cols[m.group(1)] = m.group(3) or ""; return
        m = re.match(r"COMMENT ON TABLE .* IS (NULL|'(.*)')$", s, re.S)
        if m: self.tcom = m.group(2) or ""; return
        m = re.match(r"ALTER TABLE `[^`]+`\.`[^`]+`\.`[^`]+` ALTER COLUMN `(\w+)` (SET|UNSET) TAGS \((.*)\)$", s)
        if m:
            if m.group(1) == self.ignora: return
            if m.group(2) == "SET":
                for t, v in re.findall(r"'(\w+)' = '([^']*)'", m.group(3)): self.ctags.setdefault(m.group(1), {})[t] = v
            else:
                for t in re.findall(r"'(\w+)'", m.group(3)): self.ctags.get(m.group(1), {}).pop(t, None)
            return
        m = re.match(r"ALTER TABLE `[^`]+`\.`[^`]+`\.`[^`]+` (SET|UNSET) TAGS \((.*)\)$", s)
        if m:
            if m.group(1) == "SET":
                for t, v in re.findall(r"'(\w+)' = '([^']*)'", m.group(2)): self.ttags[t] = v
            else:
                for t in re.findall(r"'(\w+)'", m.group(2)): self.ttags.pop(t, None)
            return
        raise AssertionError("sentencia no esperada: " + s[:90])

    def createDataFrame(self, rows, schema): return FakeDF(rows, lambda t, r: self.tablas.setdefault(t, []).append(r))


class FakeResp:
    def __init__(self, d): self.b = json.dumps(d).encode()
    def read(self): return self.b
    def __enter__(self): return self
    def __exit__(self, *a): return False


def poner_red(md):
    """Simula ClickUp: md=None -> sin lectura (el token no existe); si no, devuelve esa tarea."""
    def fake(req, timeout=0):
        u = req.full_url if hasattr(req, "full_url") else str(req)
        if u.endswith("/user"): raise urllib.error.HTTPError(u, 400, "x", {}, io.BytesIO(b""))
        if "/task/" in u: return FakeResp({"markdown_description": md, "status": {"status": "doc"}})
        return FakeResp({"teams": []})
    urllib.request.urlopen = fake



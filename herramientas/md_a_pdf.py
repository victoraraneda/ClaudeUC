"""Convierte un .md simple (titulos, tablas, listas, casillas, codigo, negritas) a PDF usando Edge o Chrome en modo headless.
Sin dependencias externas ni descargas. Uso: python -I md_a_pdf.py entrada.md salida.pdf [--titulo "Titulo del documento"]"""
import html, pathlib, re, subprocess, sys, tempfile, time

NAVEGADORES = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
               r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"]


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?![*\w])", r"<em>\1</em>", s)
    return s


def convertir(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"): j += 1
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j])) + "</pre>"); i = j + 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", l)
        if m: out.append(f"<h{len(m.group(1))}>{inline(m.group(2))}</h{len(m.group(1))}>"); i += 1; continue
        if l.strip() == "---": out.append("<hr>"); i += 1; continue
        if l.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|?\s*$", lines[i + 1]):
            cab = [c.strip() for c in l.strip().strip("|").split("|")]
            j, filas = i + 2, []
            while j < len(lines) and lines[j].startswith("|"):
                filas.append([c.strip() for c in lines[j].strip().strip("|").split("|")]); j += 1
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in cab) + "</tr></thead><tbody>"
            for f in filas: t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in f) + "</tr>"
            out.append(t + "</tbody></table>"); i = j; continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", l):
            orden = bool(re.match(r"^\s*\d+\.", l)); tag = "ol" if orden else "ul"; items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                txt = re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i])
                txt = re.sub(r"^\[ \]\s*", "☐ ", txt); txt = re.sub(r"^\[x\]\s*", "☑ ", txt)
                items.append(f"<li>{inline(txt)}</li>"); i += 1
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>"); continue
        if l.strip() == "": i += 1; continue
        par = [l]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|\||```|---$|\s*([-*]|\d+\.)\s+)", lines[i]):
            par.append(lines[i]); i += 1
        out.append("<p>" + inline(" ".join(par)) + "</p>")
    return "\n".join(out)


CSS = """@page{size:A4;margin:18mm 16mm}
body{font-family:'Segoe UI',Arial,sans-serif;font-size:10.5pt;line-height:1.45;color:#1a1a1a}
h1{font-size:20pt;margin:0 0 6pt;color:#12355b}h2{font-size:14pt;margin:16pt 0 6pt;color:#12355b;border-bottom:1px solid #c9d3df;padding-bottom:2pt}
h3{font-size:11.5pt;margin:12pt 0 4pt}p{margin:5pt 0}ul,ol{margin:4pt 0 4pt 18pt;padding:0}li{margin:2pt 0}
table{border-collapse:collapse;width:100%;margin:8pt 0;font-size:9.5pt;page-break-inside:auto}tr{page-break-inside:avoid}
th{background:#e8eef5;text-align:left}th,td{border:1px solid #c9d3df;padding:4pt 6pt;vertical-align:top}
code{font-family:Consolas,monospace;font-size:9pt;background:#f1f3f5;padding:0 2pt;border-radius:2pt}
pre{font-family:Consolas,monospace;font-size:8.5pt;background:#f1f3f5;border:1px solid #dde2e8;padding:8pt;white-space:pre-wrap;page-break-inside:avoid}
hr{border:0;border-top:1px solid #d5dbe3;margin:12pt 0}"""


def main():
    a = sys.argv[1:]
    a_ = a
    if len(a) < 2: raise SystemExit(__doc__)
    entrada, salida = pathlib.Path(a[0]), pathlib.Path(a[1]).resolve()
    titulo = a[a.index("--titulo") + 1] if "--titulo" in a else entrada.stem
    nav = next((p for p in NAVEGADORES if pathlib.Path(p).exists()), None)
    if not nav: raise SystemExit("No se encontró Edge ni Chrome.")
    cuerpo = convertir(entrada.read_text(encoding="utf-8"))
    css = CSS
    if "--compacto" in a_:
        css = (CSS.replace("margin:18mm 16mm","margin:12mm 13mm").replace("font-size:10.5pt;line-height:1.45","font-size:9.3pt;line-height:1.32")
                  .replace("font-size:9.5pt;page-break","font-size:8.6pt;page-break").replace("h1{font-size:20pt","h1{font-size:15pt").replace("h2{font-size:14pt;margin:16pt 0 6pt","h2{font-size:11.5pt;margin:9pt 0 4pt"))
    doc = f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>{html.escape(titulo)}</title><style>{css}</style></head><body>{cuerpo}</body></html>"
    tmp = pathlib.Path(tempfile.mkdtemp()) / "doc.html"; tmp.write_text(doc, encoding="utf-8")
    perfil = tempfile.mkdtemp()
    # El navegador puede devolver el control antes de terminar de escribir el PDF: se espera a que aparezca y su tamaño se estabilice.
    if salida.exists(): salida.unlink()
    p = subprocess.Popen([nav, "--headless=new", "--disable-gpu", f"--user-data-dir={perfil}", "--no-pdf-header-footer", f"--print-to-pdf={salida}", tmp.as_uri()],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    ultimo, estable = -1, 0
    for _ in range(90):
        time.sleep(1)
        tam = salida.stat().st_size if salida.exists() else 0
        estable = estable + 1 if (tam > 0 and tam == ultimo) else 0
        ultimo = tam
        if estable >= 2: break
    if p.poll() is None: p.kill()
    if not salida.exists() or salida.stat().st_size == 0: raise SystemExit("No se generó el PDF.")
    print(f"PDF generado: {salida} ({salida.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()

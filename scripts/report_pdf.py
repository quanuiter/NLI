"""Xuất docs/BaoCao_NLI.md thành PDF, nhúng thẳng ảnh vào file (không phụ thuộc đường dẫn tương đối).

Chạy: python scripts/report_pdf.py [docs/BaoCao_NLI.md] [docs/BaoCao_NLI.pdf]
Cần: markdown-it-py, Node.js có gói playwright (Chromium).
"""
import base64
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt

src = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/BaoCao_NLI.md")
out = Path(sys.argv[2] if len(sys.argv) > 2 else "docs/BaoCao_NLI.pdf")
md = src.read_text(encoding="utf-8")

def embed(m):
    alt, rel = m.group(1), m.group(2)
    img = (src.parent / rel).resolve()
    data = base64.b64encode(img.read_bytes()).decode()
    return f"![{alt}](data:image/png;base64,{data})"

md = re.sub(r"!\[([^\]]*)\]\(([^)]+\.png)\)", embed, md)
body = MarkdownIt("commonmark", {"html": True}).enable("table").render(md)
css = """
@page { size: A4; margin: 22mm 20mm 22mm 22mm; }
body { font-family: 'DejaVu Serif', 'Times New Roman', serif; font-size: 11pt; line-height: 1.5; color: #111; }
h1 { font-size: 18pt; text-align: center; } h2 { font-size: 14pt; margin-top: 18pt; page-break-after: avoid; }
h3 { font-size: 12pt; margin-top: 12pt; page-break-after: avoid; }
p { text-align: justify; margin: 6pt 0; }
table { border-collapse: collapse; width: 100%; font-size: 8.5pt; margin: 6pt 0 10pt; page-break-inside: auto; }
th, td { border: 0.6pt solid #888; padding: 3pt 4pt; vertical-align: top; text-align: left; }
th { background: #eee; } tr { page-break-inside: avoid; }
img { max-width: 100%; display: block; margin: 6pt auto; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.5pt; }
div[align=center] { text-align: center; page-break-after: always; padding-top: 60mm; }
div[align=center] p { text-align: center; }
hr { display: none; }
"""
html = f"<!doctype html><html lang='vi'><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
tmp = out.with_suffix(".html")
tmp.write_text(html, encoding="utf-8")
import subprocess
js = """const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  await p.goto(process.argv[1]); await p.pdf({ path: process.argv[2], format: 'A4', printBackground: true,
  displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: "<div style='font-size:8pt;width:100%;text-align:center'><span class='pageNumber'></span></div>",
  margin: { top: '22mm', bottom: '22mm', left: '22mm', right: '20mm' } }); await b.close(); })();"""
subprocess.run(["node", "-e", js, tmp.resolve().as_uri(), str(out.resolve())], check=True)
tmp.unlink()
print("Đã xuất", out)

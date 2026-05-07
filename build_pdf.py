#!/usr/bin/env python3
import markdown
import pathlib

css = """
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Inter:wght@400;600;700&display=swap');

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
    font-family: 'Inter', 'Segoe UI', sans-serif;
    font-size: 11pt;
    line-height: 1.6;
    color: #1a1a2e;
    background: #ffffff;
    max-width: 900px;
    margin: 0 auto;
    padding: 2cm;
}

h1 {
    font-size: 26pt;
    font-weight: 700;
    color: #0f3460;
    border-bottom: 3px solid #e94560;
    padding-bottom: 10px;
    margin: 30px 0 20px;
}

h2 {
    font-size: 17pt;
    font-weight: 700;
    color: #16213e;
    border-left: 5px solid #e94560;
    padding-left: 12px;
    margin: 35px 0 15px;
    page-break-before: auto;
}

h3 {
    font-size: 13pt;
    font-weight: 600;
    color: #0f3460;
    margin: 25px 0 10px;
    border-bottom: 1px solid #e0e0e0;
    padding-bottom: 4px;
}

h4 {
    font-size: 11pt;
    font-weight: 600;
    color: #333;
    margin: 18px 0 8px;
}

p { margin: 8px 0; }

pre, code {
    font-family: 'JetBrains Mono', 'Courier New', monospace;
    font-size: 9pt;
}

pre {
    background: #0d1117;
    color: #c9d1d9;
    border: 1px solid #30363d;
    border-left: 4px solid #e94560;
    border-radius: 6px;
    padding: 14px 16px;
    margin: 12px 0;
    white-space: pre;
    overflow-x: auto;
    line-height: 1.5;
}

code {
    background: #f0f0f0;
    color: #c0392b;
    padding: 2px 5px;
    border-radius: 3px;
    font-size: 9pt;
}

pre code {
    background: transparent;
    color: #c9d1d9;
    padding: 0;
    border-radius: 0;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin: 14px 0;
    font-size: 10pt;
}

th {
    background: #0f3460;
    color: #ffffff;
    padding: 8px 12px;
    text-align: left;
    font-weight: 600;
}

td {
    padding: 7px 12px;
    border-bottom: 1px solid #e0e0e0;
    vertical-align: top;
}

tr:nth-child(even) td { background: #f8f9fa; }

blockquote {
    border-left: 4px solid #e94560;
    background: #fff8f8;
    padding: 10px 16px;
    margin: 12px 0;
    border-radius: 0 6px 6px 0;
    color: #555;
}

hr {
    border: none;
    border-top: 2px solid #e0e0e0;
    margin: 30px 0;
}

ul, ol {
    padding-left: 22px;
    margin: 8px 0;
}

li { margin: 4px 0; }

strong { color: #0f3460; }

@page {
    size: A4;
    margin: 2cm 2.2cm;
    @bottom-right {
        content: counter(page);
        font-size: 9pt;
        color: #888;
    }
}

@media print {
    h2 { page-break-before: always; }
    h2:first-of-type { page-break-before: avoid; }
    pre, table { page-break-inside: avoid; }
}
"""

def build(md_file, out_file, title):
    src = pathlib.Path(md_file).read_text()
    body = markdown.markdown(
        src,
        extensions=['tables', 'fenced_code', 'codehilite', 'toc'],
        extension_configs={'codehilite': {'css_class': 'highlight', 'guess_lang': False}}
    )
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<style>{css}</style>
</head>
<body>
{body}
</body>
</html>"""
    import subprocess
    html_path = out_file.replace('.pdf', '.html')
    pathlib.Path(html_path).write_text(html)
    result = subprocess.run(
        ['weasyprint', html_path, out_file],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print("weasyprint stderr:", result.stderr[-500:])
    else:
        print(f"Created: {out_file}")
    pathlib.Path(html_path).unlink()

build(
    '/home/eduardo/bug-bounty-guide/bug_bounty_guide.md',
    '/home/eduardo/bug-bounty-guide/bug_bounty_guide.pdf',
    "Bug Bounty Hunter's Field Guide"
)
build(
    '/home/eduardo/bug-bounty-guide/summary.md',
    '/home/eduardo/bug-bounty-guide/summary.pdf',
    "Bug Bounty Hunter — Quick Reference"
)

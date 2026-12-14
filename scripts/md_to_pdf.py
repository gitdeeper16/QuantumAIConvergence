#!/usr/bin/env python3
"""
Convert Markdown manuscript to PDF using markdown + weasyprint.
"""

import markdown
import weasyprint
from pathlib import Path

# Paths
md_file = Path("paper/industrial_architecture_llm_quantum_v1.0.md")
html_file = Path("paper/manuscript.html")
pdf_file = Path("paper/industrial_architecture_llm_quantum_v1.0.pdf")

# Read Markdown
print(f"Reading: {md_file}")
md_text = md_file.read_text(encoding="utf-8")

# Convert Markdown → HTML
print("Converting Markdown → HTML...")
html_body = markdown.markdown(
    md_text,
    extensions=[
        "tables",
        "fenced_code",
        "footnotes",
        "toc",
        "attr_list",
        "md_in_html",
    ]
)

# Wrap in HTML template with CSS
html_full = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Industrial Architecture of Two Emerging Technology Layers</title>
<style>
  @page {{
    size: A4;
    margin: 2cm;
    @bottom-center {{
      content: counter(page);
      font-size: 9pt;
      color: #666;
    }}
  }}
  body {{
    font-family: "Times New Roman", "Liberation Serif", serif;
    font-size: 11pt;
    line-height: 1.5;
    color: #1a1a1a;
  }}
  h1 {{
    font-size: 18pt;
    font-weight: bold;
    margin-top: 1.5em;
    margin-bottom: 0.5em;
    page-break-after: avoid;
    border-bottom: 1px solid #ccc;
    padding-bottom: 0.3em;
  }}
  h2 {{
    font-size: 14pt;
    font-weight: bold;
    margin-top: 1.2em;
    margin-bottom: 0.4em;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 12pt;
    font-weight: bold;
    margin-top: 1em;
    margin-bottom: 0.3em;
    page-break-after: avoid;
  }}
  p {{
    margin: 0.6em 0;
    text-align: justify;
  }}
  table {{
    border-collapse: collapse;
    width: 100%;
    margin: 1em 0;
    font-size: 9pt;
    page-break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #ccc;
    padding: 6px 8px;
    text-align: left;
    vertical-align: top;
  }}
  th {{
    background-color: #f0f0f0;
    font-weight: bold;
  }}
  img {{
    max-width: 100%;
    height: auto;
    display: block;
    margin: 1em auto;
    page-break-inside: avoid;
  }}
  code {{
    font-family: "Courier New", "Liberation Mono", monospace;
    font-size: 9pt;
    background-color: #f5f5f5;
    padding: 2px 4px;
    border-radius: 3px;
  }}
  pre {{
    background-color: #f5f5f5;
    padding: 1em;
    border-radius: 3px;
    overflow-x: auto;
    font-size: 8.5pt;
    page-break-inside: avoid;
  }}
  blockquote {{
    border-left: 3px solid #ccc;
    margin: 1em 0;
    padding-left: 1em;
    color: #555;
    font-style: italic;
  }}
  a {{
    color: #1F3A5F;
    text-decoration: none;
  }}
  ul, ol {{
    margin: 0.5em 0;
    padding-left: 2em;
  }}
  li {{
    margin: 0.3em 0;
  }}
  hr {{
    border: none;
    border-top: 1px solid #ccc;
    margin: 1.5em 0;
  }}
</style>
</head>
<body>
{html_body}
</body>
</html>
"""

# Write HTML
print(f"Writing HTML: {html_file}")
html_file.write_text(html_full, encoding="utf-8")

# Convert HTML → PDF
print(f"Converting HTML → PDF: {pdf_file}")
weasyprint.HTML(filename=str(html_file), base_url=str(Path.cwd())).write_pdf(str(pdf_file))

# Verify
size = pdf_file.stat().st_size
print(f"✅ PDF created: {pdf_file}")
print(f"   Size: {size:,} bytes ({size/1024:.1f} KB)")

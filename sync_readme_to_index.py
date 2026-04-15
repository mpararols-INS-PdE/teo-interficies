#!/usr/bin/env python3
"""
Genera index.html a partir del contingut de README.md.

Ús:
  python3 sync_readme_to_index.py

Dependència:
  pip install markdown
"""

from pathlib import Path
import html
import re
import sys

try:
    import markdown  # pip install markdown
except ImportError:
    print("Falta el paquet 'markdown'. Instal·la'l amb: pip install markdown")
    sys.exit(1)


ROOT = Path(__file__).resolve().parent
README = ROOT / "README.md"
INDEX = ROOT / "index.html"


def extract_title(md_text: str) -> str:
    match = re.search(r"^\s*#\s+(.+)$", md_text, re.MULTILINE)
    return match.group(1).strip() if match else "Documentació"


def indent_html(text: str, spaces: int = 4) -> str:
    pad = " " * spaces
    return "\n".join((pad + line) if line.strip() else line for line in text.splitlines())


def build_html(title: str, body_html: str) -> str:
    safe_title = html.escape(title)
    return f"""<!DOCTYPE html>
<html lang=\"ca\">
<head>
    <meta charset=\"UTF-8\" />
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
    <title>{safe_title}</title>
    <link rel=\"stylesheet\" href=\"styles.css\" />
</head>
<body>
    <main class=\"container markdown-content\">
{body_html}
    </main>

    <script src=\"https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js\"></script>
    <script>
      mermaid.initialize({{ startOnLoad: true }});
    </script>
    <script src=\"script.js\"></script>
</body>
</html>
"""


def main() -> None:
    if not README.exists():
        print(f"No s'ha trobat el fitxer: {README}")
        sys.exit(1)

    md_text = README.read_text(encoding="utf-8")
    title = extract_title(md_text)

    body_html = markdown.markdown(
        md_text,
        extensions=[
            "extra",
            "fenced_code",
            "tables",
            "toc",
            "sane_lists",
        ],
    )

    final_html = build_html(title, indent_html(body_html, 8))
    INDEX.write_text(final_html, encoding="utf-8")

    print(f"OK: {README.name} -> {INDEX.name}")


if __name__ == "__main__":
    main()

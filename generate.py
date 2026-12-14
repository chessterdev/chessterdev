"""Genera dark_mode.svg y light_mode.svg. Edita los datos de abajo."""
import base64
import re
from xml.sax.saxutils import escape

USER = "chessterdev"
NAME = ("Jhonatan", "Mendoza Sulcaray")
ROLE = "Computing & Informatics graduate"
PLACE = "IESTP José Pardo · Lima, Peru"
STATUS = "Open to internships"
FOCUS = "Software · Data · IT Support"

STACK = [
    ("Languages", [("Python", "python"), ("Java", "java"), ("SQL", None), ("JavaScript", "javascript")]),
    ("Backend", [("Spring Boot", "spring"), ("FastAPI", "fastapi"), ("REST APIs", None)]),
    ("Data", [("Pandas", "pandas"), ("NumPy", "numpy"), ("scikit-learn", "scikitlearn")]),
    ("Databases", [("SQL Server", "microsoftsqlserver"), ("MySQL", "mysql"), ("Oracle", "oracle")]),
    ("Cloud & Tools", [("OCI", None), ("Google Cloud", None), ("Git", "git"), ("Linux", "linux")]),
    ("IT Support", [("Windows", "windows11"), ("LAN Networks", None), ("Help Desk", None), ("Hardware", None)]),
    ("AI", [("RAG", None), ("n8n", None), ("Prompt Engineering", None)]),
]
PROJECTS = [
    ("Mindloom", "Knowledge API on OCI", "Spring Boot · FastAPI · Oracle ADB"),
    ("Telecom X", "ETL + customer churn model", "Pandas · scikit-learn"),
]
CERTS = [
    ("OCI Foundations Associate", "Oracle · 2026"),
    ("ONE Data Science Program", "Alura Latam / Oracle · 2026"),
    ("Python Intermediate", "UNI · 2025"),
    ("SQL Server Databases 1 & 2", "UNI · 2025"),
    ("IT Essentials", "Cisco · 2023"),
    ("GitHub Foundations", "DataCamp · 2026"),
]

SANS = "'Segoe UI', -apple-system, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, Consolas, Menlo, 'DejaVu Sans Mono', monospace"
THEMES = {
    "dark_mode.svg": dict(bg="#0b0d17", panel="#141728", line="#262a42", text="#eef0ff",
                          soft="#9aa0c3", a="#a78bfa", b="#2dd4bf"),
    "light_mode.svg": dict(bg="#ffffff", panel="#f5f6fd", line="#e2e4f3", text="#14162b",
                           soft="#5b6082", a="#7c3aed", b="#0d9488"),
}


# Logos que se pierden sobre fondo oscuro
LIGHTEN = {"pandas": "#d6d3ff", "mysql": "#5fb4d9"}


def icon(name, theme):
    with open(f"icons/{name}.svg", encoding="utf-8") as f:
        data = f.read()
    if theme == "dark_mode.svg" and name in LIGHTEN:
        data = re.sub(r'fill="#[0-9a-fA-F]{3,6}"', f'fill="{LIGHTEN[name]}"', data)
    return base64.b64encode(data.encode()).decode()


def text(x, y, value, size, color, weight=400, font=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" {extra}>{escape(value)}</text>')


def box(x, y, w, h, r, fill, stroke):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'


def render(c, theme, avatar):
    center = 'text-anchor="middle"'
    s = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="640" viewBox="0 0 1000 640">',
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["a"]}"/>'
        f'<stop offset="1" stop-color="{c["b"]}"/></linearGradient>'
        f'<radialGradient id="glow"><stop offset="0" stop-color="{c["a"]}" stop-opacity="0.35"/>'
        f'<stop offset="1" stop-color="{c["a"]}" stop-opacity="0"/></radialGradient>'
        '<clipPath id="round"><circle cx="165" cy="164" r="112"/></clipPath></defs>',
        box(0.5, 0.5, 999, 639, 22, c["bg"], c["line"]),
        '<circle cx="165" cy="164" r="158" fill="url(#glow)"/>',
        f'<image href="data:image/png;base64,{avatar}" x="53" y="52" width="224" height="224" clip-path="url(#round)"/>',
        '<circle cx="165" cy="164" r="121" fill="none" stroke="url(#g)" stroke-width="4"/>',
        text(165, 332, NAME[0], 34, c["text"], 700, extra=center),
        text(165, 364, NAME[1], 22, c["text"], extra=center),
        text(165, 396, ROLE, 14, c["soft"], extra=center),
        text(165, 417, PLACE, 14, c["soft"], extra=center),
        box(62, 436, 206, 34, 17, c["panel"], c["line"]),
        '<circle cx="87" cy="453" r="5" fill="#22c55e"><animate attributeName="opacity" '
        'values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/></circle>',
        text(174, 458, STATUS, 14, c["text"], 700, extra=center),
        box(24, 492, 282, 124, 14, c["panel"], c["line"]),
        text(44, 521, "EXPERIENCE", 11, c["b"], 700, MONO),
        text(44, 548, "IT Support Intern", 16, c["text"], 700),
        text(44, 570, "IESTP José Pardo · 2023", 13, c["soft"]),
        text(44, 596, "Hardware · LAN · Help Desk", 13, c["soft"]),
        text(334, 48, FOCUS, 20, "url(#g)", 700),
    ]

    y = 66
    for label, items in STACK:
        s.append(text(334, y + 19, label, 13, c["soft"]))
        x = 440
        for item, logo in items:
            label_w = round(len(item) * 7.2)
            pad = 22 if logo else 0
            width = label_w + pad + 22
            s.append(box(x, y, width, 28, 14, c["panel"], c["line"]))
            if logo:
                s.append(f'<image href="data:image/svg+xml;base64,{icon(logo, theme)}" '
                         f'x="{x + 10}" y="{y + 6}" width="16" height="16"/>')
            s.append(text(x + 11 + pad, y + 19, item, 12, c["text"], font=MONO,
                          extra=f'textLength="{label_w}" lengthAdjust="spacingAndGlyphs"'))
            x += width + 8
        y += 34

    for i, (title, detail, tag) in enumerate(PROJECTS):
        x = 334 + i * 325
        s.append(box(x, 318, 317, 100, 14, c["panel"], c["line"]))
        s.append(f'<rect x="{x + 18}" y="318" width="44" height="4" rx="2" fill="url(#g)"/>')
        s.append(text(x + 18, 352, title, 18, c["text"], 700))
        s.append(text(x + 18, 376, detail, 14, c["soft"]))
        s.append(text(x + 18, 401, tag, 12, c["b"], font=MONO))

    s.append(box(334, 432, 642, 184, 14, c["panel"], c["line"]))
    s.append(text(354, 461, "CERTIFICATIONS", 11, c["b"], 700, MONO))
    for i, (title, issuer) in enumerate(CERTS):
        x = 354 + (i % 2) * 320
        y = 490 + (i // 2) * 44
        s.append(f'<circle cx="{x + 4}" cy="{y - 5}" r="4" fill="url(#g)"/>')
        s.append(text(x + 18, y, title, 14, c["text"], 700))
        s.append(text(x + 18, y + 18, issuer, 12, c["soft"]))
    s.append("</svg>")
    return "\n".join(s) + "\n"


if __name__ == "__main__":
    with open("avatar.png", "rb") as f:
        avatar = base64.b64encode(f.read()).decode()
    for name, colors in THEMES.items():
        with open(name, "w", encoding="utf-8") as f:
            f.write(render(colors, name, avatar))

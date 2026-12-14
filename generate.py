"""Genera dark_mode.svg y light_mode.svg. Edita los datos de abajo."""
import base64
import json
import os
import urllib.request
from xml.sax.saxutils import escape

USER = "chessterdev"
NAME = ("Jhonatan", "Mendoza Sulcaray")
ROLE = "Computing & Informatics graduate"
PLACE = "IESTP José Pardo · Lima, Peru"
STATUS = "Open to internships"
FOCUS = "Software · Data · IT Support"

STACK = [
    ("Languages", ["Python", "Java", "SQL", "JavaScript"]),
    ("Backend", ["Spring Boot", "FastAPI", "REST APIs"]),
    ("Data", ["Pandas", "NumPy", "scikit-learn"]),
    ("Databases", ["SQL Server", "MySQL", "Oracle"]),
    ("Tools", ["Git", "Linux", "OCI"]),
]
PROJECTS = [
    ("Mindloom", "Knowledge API on OCI", "Hackathon ONE"),
    ("Telecom X", "ETL + customer churn model", "Data challenge"),
]
CERT = "Oracle Cloud Infrastructure Foundations Associate · 2026"

SANS = "'Segoe UI', -apple-system, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, Consolas, Menlo, 'DejaVu Sans Mono', monospace"
THEMES = {
    "dark_mode.svg": dict(bg="#0b0d17", panel="#141728", line="#262a42", text="#eef0ff",
                          soft="#9aa0c3", a="#a78bfa", b="#2dd4bf"),
    "light_mode.svg": dict(bg="#ffffff", panel="#f5f6fd", line="#e2e4f3", text="#14162b",
                           soft="#5b6082", a="#7c3aed", b="#0d9488"),
}


def stats():
    """Cifras de GitHub. Sin token muestra '--'."""
    labels = ("Repositories", "Followers", "Contributions / year")
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return [(label, "--") for label in labels]
    query = """query($u:String!){user(login:$u){
      followers{totalCount}
      repositories(ownerAffiliations:OWNER,privacy:PUBLIC){totalCount}
      contributionsCollection{contributionCalendar{totalContributions}}}}"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"u": USER}}).encode(),
        headers={"Authorization": f"bearer {token}"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        user = json.load(res)["data"]["user"]
    values = (
        user["repositories"]["totalCount"],
        user["followers"]["totalCount"],
        user["contributionsCollection"]["contributionCalendar"]["totalContributions"],
    )
    return [(label, str(value)) for label, value in zip(labels, values)]


def text(x, y, value, size, color, weight=400, font=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" {extra}>{escape(value)}</text>')


def box(x, y, w, h, r, fill, stroke):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'


def render(c, avatar, figures):
    center = 'text-anchor="middle"'
    s = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="580" viewBox="0 0 1000 580">',
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["a"]}"/>'
        f'<stop offset="1" stop-color="{c["b"]}"/></linearGradient>'
        f'<radialGradient id="glow"><stop offset="0" stop-color="{c["a"]}" stop-opacity="0.35"/>'
        f'<stop offset="1" stop-color="{c["a"]}" stop-opacity="0"/></radialGradient>'
        '<clipPath id="round"><circle cx="175" cy="170" r="116"/></clipPath></defs>',
        box(0.5, 0.5, 999, 579, 22, c["bg"], c["line"]),
        '<circle cx="175" cy="170" r="165" fill="url(#glow)"/>',
        f'<image href="data:image/png;base64,{avatar}" x="59" y="54" width="232" height="232" clip-path="url(#round)"/>',
        '<circle cx="175" cy="170" r="125" fill="none" stroke="url(#g)" stroke-width="4"/>',
        text(175, 342, NAME[0], 34, c["text"], 700, extra=center),
        text(175, 374, NAME[1], 22, c["text"], 400, extra=center),
        text(175, 407, ROLE, 14, c["soft"], extra=center),
        text(175, 428, PLACE, 14, c["soft"], extra=center),
        '<rect x="80" y="448" width="190" height="34" rx="17" fill="url(#g)"/>',
        text(175, 470, STATUS, 14, c["bg"], 700, extra=center),
        text(175, 510, f"@{USER}", 13, c["soft"], font=MONO, extra=center),
    ]

    s.append(text(350, 52, FOCUS, 20, "url(#g)", 700))
    y = 74
    for label, items in STACK:
        s.append(text(350, y + 19, label, 13, c["soft"]))
        x = 450
        for item in items:
            width = round(len(item) * 7.8 + 26)
            s.append(box(x, y, width, 28, 14, c["panel"], c["line"]))
            s.append(text(x + width / 2, y + 19, item, 13, c["text"], font=MONO,
                          extra=f'{center} textLength="{width - 26}" lengthAdjust="spacingAndGlyphs"'))
            x += width + 8
        y += 38

    for i, (title, detail, tag) in enumerate(PROJECTS):
        x = 350 + i * 316
        s.append(box(x, 282, 302, 100, 14, c["panel"], c["line"]))
        s.append(f'<rect x="{x + 18}" y="282" width="44" height="4" rx="2" fill="url(#g)"/>')
        s.append(text(x + 18, 316, title, 18, c["text"], 700))
        s.append(text(x + 18, 341, detail, 14, c["soft"]))
        s.append(text(x + 18, 365, tag, 12, c["b"], font=MONO))

    s.append(box(350, 398, 618, 42, 12, c["panel"], c["line"]))
    s.append('<circle cx="374" cy="419" r="6" fill="url(#g)"/>')
    s.append(text(390, 424, CERT, 14, c["text"]))

    for i, (label, value) in enumerate(figures):
        x = 350 + i * 210
        s.append(box(x, 456, 198, 90, 14, c["panel"], c["line"]))
        s.append(text(x + 99, 500, value, 30, "url(#g)" if value != "--" else c["soft"], 700, extra=center))
        s.append(text(x + 99, 526, label, 12, c["soft"], extra=center))
    s.append("</svg>")
    return "\n".join(s) + "\n"


if __name__ == "__main__":
    with open("avatar.png", "rb") as f:
        avatar = base64.b64encode(f.read()).decode()
    figures = stats()
    for name, colors in THEMES.items():
        with open(name, "w", encoding="utf-8") as f:
            f.write(render(colors, avatar, figures))

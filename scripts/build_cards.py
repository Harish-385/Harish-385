"""Generate self-contained, linked image cards for the GitHub profile."""

from pathlib import Path
from xml.sax.saxutils import escape

OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "cards"

# The shorter copy keeps both columns readable on phones.
PROJECTS = [
    (
        "learn2lead",
        "Industry",
        "Learn2Lead",
        "Get résumé feedback and practice interviews with AI.",
        "AI career prep and|interview practice",
    ),
    (
        "rit",
        "Industry",
        "RIT Website",
        "Campus portal for Ramco Institute of Technology.",
        "Campus portal for|students and faculty",
    ),
    (
        "mill",
        "Industry",
        "Raw Mill Control",
        "Predict mill residue and simulate process controls.",
        "Predictive process|control simulation",
    ),
    (
        "studymate",
        "RAG",
        "StudyMate AI",
        "Ask questions and find answers in your study materials.",
        "Answers grounded|in your study notes",
    ),
    (
        "bifacial",
        "Research",
        "Bifacial PV",
        "Estimate solar panel losses from sensor readings.",
        "Solar energy loss|estimation",
    ),
    (
        "certora",
        "Other",
        "Certora",
        "Issue and verify certificates on the blockchain.",
        "Blockchain certificate|verification",
    ),
    (
        "toknix",
        "Other",
        "Toknix",
        "Compare model costs and estimate token usage.",
        "Token estimates and|model pricing",
    ),
    (
        "repositories",
        "GitHub",
        "All repositories",
        "Explore more of my code and experiments.",
        "More code and|experiments",
    ),
]

TAGS = {
    "learn2lead": ("React", "Django", "Multi-Agent AI"),
    "rit": ("React", "Django", "PostgreSQL"),
    "mill": ("Python", "XGBoost", "Fuzzy Logic"),
    "studymate": ("FastAPI", "React", "LangChain"),
    "bifacial": ("React", "FastAPI", "TypeScript"),
    "certora": ("React", "Flask", "Ethereum"),
    "toknix": ("Python", "FastAPI", "tiktoken"),
}

# Icons use a 24-unit grid.
LINKS = [
    (
        "portfolio",
        "Portfolio",
        "harish-385.vercel.app",
        "M3 5h18v14H3z M3 9h18 M8 9v10",
    ),
    (
        "linkedin",
        "LinkedIn",
        "in/harish385",
        "M5 9v11 M5 4v1 M10 20V9m0 5a5 5 0 0 1 10 0v6",
    ),
    ("github", "GitHub", "Harish-385", "M7 6l-5 6 5 6 M17 6l5 6-5 6 M14 3l-4 18"),
    ("email", "Email", "harish9123456@gmail.com", "M2 5h20v14H2z M2 6l10 7L22 6"),
]

STYLE = """
  svg { color: #101114; font-family: Arial, Helvetica, sans-serif; }
  .paper { fill: #f7f8fa; stroke: #d9dce1; }
  .sub { fill: #444950; }
  .title { font-family: "Times New Roman", Times, serif; }
  .edge { stroke: #c6cbd1; }
  .shine { opacity: 0; }
  @media (prefers-color-scheme: dark) {
    svg { color: #fafafa; }
    .paper { fill: #141619; stroke: #33373d; }
    .sub { fill: #cbd0d6; }
    .edge { stroke: #42474e; }
  }
  .tag { fill: currentColor; opacity: .075; }
  .live-dot { opacity: .85; }
  @media (prefers-reduced-motion: no-preference) {
    .project .shine, .social .shine { animation: sweep 7s ease-in-out infinite both; }
    .spark { animation: nudge 7s ease-in-out infinite both; }
    .live-dot { animation: pulse 2.8s ease-in-out infinite; }
  }
  @keyframes sweep {
    0% { opacity: 0; transform: translateX(-45%); }
    12%, 42% { opacity: .20; }
    60%, 100% { opacity: 0; transform: translateX(145%); }
  }
  @keyframes nudge {
    0%, 24%, 56%, 100% { transform: translate(0, 0); }
    38% { transform: translate(2.5px, -2.5px); }
  }
  @keyframes pulse {
    0%, 100% { opacity: .30; }
    50% { opacity: .95; }
  }
"""


def card(w, h, title, content, index, mobile):
    radius = 10 if mobile else 13
    is_project = h > 100
    delay = (0.15 + index * 0.34) if is_project else (0.05 + index * 0.30)
    kind = "project" if is_project else "social"
    arrow = 12 if mobile else 16
    inset = 16 if mobile else 27
    y = (h - arrow) / 2 if h < 100 else inset
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
  <title>{escape(title)}</title>
  <style>{STYLE}
    .{kind} .shine {{ animation-delay: {delay:.2f}s; }}
    .spark {{ animation-delay: {delay:.2f}s; }}
  </style>
  <defs>
    <linearGradient id="light">
      <stop stop-color="currentColor" stop-opacity="0"/>
      <stop offset=".58" stop-color="currentColor"/>
      <stop offset="1" stop-color="currentColor" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>
  </defs>
  <rect class="paper" x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{radius}"/>
  <g class="{"project" if h > 100 else "social"}" clip-path="url(#frame)">
    <g class="shine"><rect transform="skewX(-20)" x="0" width="{w * 0.42}" height="{h}" fill="url(#light)"/></g>
  </g>
  <g fill="currentColor">
    {content}
  </g>
  <g transform="translate({w - inset - arrow} {y})">
    <path class="spark" d="M0 {arrow}L{arrow} 0M1 0H{arrow}V{arrow - 1}" stroke="currentColor" stroke-width="1.6" fill="none"/>
  </g>
</svg>
"""


def project(row, index, mobile):
    key, category, title, summary, short = row
    w, h, x = (202, 204, 15) if mobile else (490, 185, 24)
    lines = short.split("|") if mobile else [summary]
    copy = [
        f'<text x="{x}" y="{26 if mobile else 34}" font-size="{12 if mobile else 13}" font-weight="600" letter-spacing="1.4">{category.upper()}</text>',
        f'<text class="title" x="{x - 1}" y="{62 if mobile else 78}" font-size="{23 if mobile else 34}">{title}</text>',
        f'<path class="edge" d="M{x} {78 if mobile else 95}H{w - x}"/>',
    ]
    for i, line in enumerate(lines):
        copy.append(
            f'<text class="sub" x="{x}" y="{101 + i * 20 if mobile else 123}" font-size="{15 if mobile else 17}">{escape(line)}</text>'
        )
    tags = TAGS.get(key, ("View on GitHub",))
    left, top = x, 135 if mobile else 140
    for i, tag in enumerate(tags):
        if mobile and i == 2:
            left, top = x, 164
        width = len(tag) * (7 if mobile else 8) + 19
        copy.append(
            f'<rect class="tag" x="{left}" y="{top}" width="{width}" height="24" rx="5"/>'
        )
        copy.append(
            f'<text x="{left + width / 2}" y="{top + 17}" font-size="{13 if mobile else 14}" text-anchor="middle">{tag}</text>'
        )
        left += width + 7
    destination = "REPO" if key in {"mill", "studymate"} else "LIVE"
    if key != "repositories":
        if destination == "LIVE":
            cx = w - (72 if mobile else 92)
            cy = 22 if mobile else 30
            r = 2.5 if mobile else 3
            copy.append(f'<circle class="live-dot" cx="{cx}" cy="{cy}" r="{r}"/>')
        copy.append(
            f'<text class="sub" text-anchor="end" x="{w - (36 if mobile else 55)}" '
            f'y="{26 if mobile else 34}" font-size="{11 if mobile else 12}" letter-spacing=".8">{destination}</text>'
        )
    return card(w, h, title, "\n    ".join(copy), index, mobile)


def social(row, index, mobile):
    _, title, detail, icon = row
    w, h = (202, 56) if mobile else (490, 64)
    content = f"""<path transform="translate({15 if mobile else 22} {h // 2 - 12})" d="{icon}" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
    <text x="{50 if mobile else 62}" y="{h // 2 + 6}" font-size="18" font-weight="600">{title}</text>"""
    if not mobile:
        content += f'<text class="sub" x="175" y="38" font-size="16">{detail}</text>'
    return card(w, h, title, content, index, mobile)


def build():
    OUTPUT.mkdir(exist_ok=True)
    for rows, render in [(PROJECTS, project), (LINKS, social)]:
        for index, row in enumerate(rows):
            for suffix in ("", "-mobile"):
                path = OUTPUT / f"{row[0]}{suffix}.svg"
                path.write_text(render(row, index, bool(suffix)), encoding="utf8")


if __name__ == "__main__":
    build()

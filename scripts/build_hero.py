"""Build responsive, self-contained monochrome profile banners."""

from base64 import b64encode
from io import BytesIO
from pathlib import Path

from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def encode_portrait(width):
    buffer = BytesIO()
    with Image.open(ASSETS / "portrait.png") as image:
        image.thumbnail((width, width), Image.Resampling.LANCZOS)
        image.save(buffer, "WEBP", quality=92, method=6)
    return b64encode(buffer.getvalue()).decode("ascii")


STYLE = """
  svg { color: #090a0c; }
  .paper { fill: #f7f8fa; }
  .bands { stroke: #e7eaee; }
  .label, .tools { font-family: Arial, Helvetica, sans-serif; }
  .name, .motto { font-family: "Times New Roman", Times, serif; }
  .motto { font-style: italic; }
  .frame { stroke: currentColor; opacity: .65; }
  .accent { stroke: currentColor; }
  @media (prefers-color-scheme: dark) {
    svg { color: #fafafa; }
    .paper { fill: #141619; }
    .bands { stroke: #202327; }
  }
  @media (prefers-reduced-motion: no-preference) {
    .bands { animation: drift 16s ease-in-out infinite alternate; }
    .frame { animation: draw 1.7s cubic-bezier(.2,.7,.2,1) both; }
    .accent { animation: draw 1.1s .35s cubic-bezier(.2,.7,.2,1) both; }
  }

  .gleam { opacity: 0; }
  @media (prefers-reduced-motion: no-preference) {
    .gleam { animation: gleam 14s ease-in-out infinite; }
  }
  @keyframes gleam {
    0%, 40%, 100% { opacity: 0; transform: translateX(-50%); }
    45% { opacity: .09; }
    69% { opacity: .09; }
    76%, 99% { opacity: 0; transform: translateX(115%); }
  }
  @keyframes drift { to { transform: translateX(5%); } }
  @keyframes draw { from { stroke-dashoffset: var(--length); } to { stroke-dashoffset: 0; } }
"""

DESKTOP = """
  <path class="bands" stroke-width="30" d="M-70 145L130 -55 M-30 190L215 -55 M392 460L912 -60 M476 460L996 -60"/>
  <path class="frame" fill="none" stroke-width="1.7" style="--length:988; stroke-dasharray:988"
        d="M1010 303H878V72H1141V303H1010"/>
  <g fill="currentColor">
    <path d="M124 65v29 M528 65v29" stroke="currentColor" stroke-width="2"/>
    <text class="label" x="158" y="89" font-size="29" letter-spacing="8" textLength="334" lengthAdjust="spacingAndGlyphs">AI ENGINEERING</text>
    <text class="name" x="117" y="210" font-size="126" textLength="583" lengthAdjust="spacingAndGlyphs">HARISH S</text>
    <text class="motto" x="121" y="265" font-size="41" letter-spacing="1.8" textLength="520" lengthAdjust="spacingAndGlyphs">Building intelligent systems.</text>
    <path class="accent" stroke-width="2" style="--length:60; stroke-dasharray:60" d="M121 315h60"/>
    <text class="tools" x="212" y="322" font-size="22" letter-spacing="2" textLength="530" lengthAdjust="spacingAndGlyphs">LLMs · RAG · AI Agents · Python · FastAPI</text>
  </g>"""

MOBILE = """
  <path class="bands" stroke-width="12" d="M-30 48L40 -22 M-20 69L70 -21 M96 255L376 -25 M130 255L410 -25"/>
  <path class="frame" fill="none" stroke-width="1.2" style="--length:452; stroke-dasharray:452"
        d="M319 169H260V61H378V169H319"/>
  <g fill="currentColor">
    <path d="M22 31v14 M209 31v14" stroke="currentColor" stroke-width="1.4"/>
    <text class="label" x="35" y="43" font-size="14" letter-spacing="3" textLength="161" lengthAdjust="spacingAndGlyphs">AI ENGINEERING</text>
    <text class="name" x="19" y="101" font-size="49" textLength="220" lengthAdjust="spacingAndGlyphs">HARISH S</text>
    <text class="motto" x="21" y="132" font-size="19" textLength="213" lengthAdjust="spacingAndGlyphs">Building intelligent systems.</text>
    <path class="accent" stroke-width="1.6" style="--length:41; stroke-dasharray:41" d="M22 153h41"/>
    <text class="tools" x="21" y="182" font-size="15" letter-spacing=".5">LLMs · RAG · AI Agents</text>
    <text class="tools" x="21" y="204" font-size="15" letter-spacing=".5">Python · FastAPI</text>
  </g>"""


def build(mobile=False):
    if mobile:
        width, height, layout = 400, 230, MOBILE
        x, y, size = 210, 46, 215
    else:
        width, height, layout = 1200, 400, DESKTOP
        x, y, size = 799, 50, 409

    portrait = encode_portrait(size * 2)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
  <title id="title">Harish S — AI Engineering</title>
  <desc id="desc">Building intelligent systems. LLMs, RAG, AI agents, Python and FastAPI.</desc>
  <style>{STYLE}</style>
  <clipPath id="bounds"><rect width="{width}" height="{height}" rx="12"/></clipPath>
  <g clip-path="url(#bounds)">
  <rect class="paper" width="{width}" height="{height}"/>
  <linearGradient id="glow">
    <stop stop-color="currentColor" stop-opacity="0"/>
    <stop offset=".55" stop-color="currentColor"/>
    <stop offset="1" stop-color="currentColor" stop-opacity="0"/>
  </linearGradient>
  <g class="gleam"><rect width="35%" height="100%" transform="skewX(-24)" fill="url(#glow)"/></g>
{layout}
  <image x="{x}" y="{y}" width="{size}" height="{height-y}" preserveAspectRatio="xMidYMax meet"
         xlink:href="data:image/webp;base64,{portrait}"/>
  </g>
</svg>
"""


if __name__ == "__main__":
    for filename, mobile in [("hero.svg", False), ("hero-mobile.svg", True)]:
        (ASSETS / filename).write_text(build(mobile), encoding="utf-8")

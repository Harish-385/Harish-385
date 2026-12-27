"""Build the animated hero using a local transparent PNG portrait."""

from base64 import b64encode
from io import BytesIO
from pathlib import Path

from PIL import Image

base = Path(__file__).resolve().parents[1]


def encode_portrait(width):
    buffer = BytesIO()
    with Image.open(base / "assets/portrait.png") as image:
        image.thumbnail((width, width), Image.Resampling.LANCZOS)
        image.save(buffer, "WEBP", quality=92, method=6)
    return b64encode(buffer.getvalue()).decode("ascii")


portrait = encode_portrait(740)
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="350" viewBox="0 0 1200 350" role="img" aria-labelledby="title desc">
<title id="title">Harish S — AI Engineering</title><desc id="desc">Building intelligent systems. Midnight navy hero with champagne orbital animation and black-and-white portrait.</desc>
<defs><clipPath id="frame"><rect width="1200" height="350" rx="12"/></clipPath><style>@media (prefers-reduced-motion:reduce){{.motion{{display:none}}}}</style></defs>
<g clip-path="url(#frame)">
<rect width="1200" height="350" fill="#0e192b"/>
<g fill="none" stroke="#d8ba84" stroke-width="1.7">
<ellipse cx="960" cy="220" rx="260" ry="128" transform="rotate(-25 960 220)" opacity=".9"/>
<ellipse cx="960" cy="220" rx="232" ry="88" transform="rotate(-35 960 220)" opacity=".7"/>
</g>
<path d="M70 47H660" stroke="#566578" stroke-width=".7"/>
<text x="65" y="150" fill="#f3eee3" font-family="Georgia, Times New Roman, serif" font-size="96" letter-spacing="2">HARISH S</text>
<text x="71" y="195" font-family="Georgia, Times New Roman, serif" font-size="24" letter-spacing="8" fill="#e2c48c">AI ENGINEERING</text>
<path d="M72 225H220" stroke="#e2c48c" stroke-width="2"/>
<text x="71" y="270" font-family="Georgia, Times New Roman, serif" font-style="italic" font-size="30" fill="#f3eee3">Building intelligent systems.</text>
<text x="72" y="310" font-family="Arial, Helvetica, sans-serif" font-size="16" fill="#bbc7d5" letter-spacing=".5">LLMs · RAG · AI Agents · Python · FastAPI</text>
<g transform="translate(960 220) rotate(-25)">
<circle cx="0" cy="-128" r="5" fill="#f1d5a2"/>
<circle class="motion" r="6" fill="#f1d5a2"><animateMotion path="M260 0 A260 128 0 1 1 -260 0 A260 128 0 1 1 260 0" dur="13s" repeatCount="indefinite"/></circle>
</g>
<g transform="translate(960 220) rotate(-35)">
<circle class="motion" r="4" fill="#f1d5a2"><animateMotion path="M-232 0 A232 88 0 1 1 232 0 A232 88 0 1 1 -232 0" dur="9s" repeatCount="indefinite"/></circle>
</g>
<image x="780" y="33" width="370" height="317" preserveAspectRatio="xMidYMax meet" xlink:href="data:image/webp;base64,{portrait}"/>
</g><rect x=".5" y=".5" width="1199" height="349" rx="12" fill="none" stroke="#34455c"/>
</svg>"""
(base / "assets/hero.svg").write_text(svg, encoding="utf-8")

mobile = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="400" height="190" viewBox="0 0 400 190">
<title>Harish S | AI Engineering</title>
<style>@media(prefers-reduced-motion:reduce){{.motion{{display:none}}}}</style>
<clipPath id="frame"><rect width="400" height="190" rx="12"/></clipPath>
<g clip-path="url(#frame)">
<rect width="400" height="190" fill="#0e192b"/>
<g transform="translate(341 120) rotate(-35)">
<ellipse rx="113" ry="60" fill="none" stroke="#d8ba84"/>
<circle class="motion" r="3" fill="#f1d5a2"><animateMotion path="M113 0A113 60 0 1 1 -113 0A113 60 0 1 1 113 0" dur="13s" repeatCount="indefinite"/></circle>
</g>
<image x="217" y="28" width="190" height="162" xlink:href="data:image/webp;base64,{encode_portrait(440)}"/>
<text x="19" y="65" font-family="Georgia,serif" font-size="40" fill="#f3eee3">HARISH S</text>
<text x="21" y="92" font-family="Arial,sans-serif" font-size="14" letter-spacing="3" fill="#e2c48c">AI ENGINEERING</text>
<path d="M21 109h52" stroke="#e2c48c"/>
<text x="21" y="137" font-family="Georgia,serif" font-style="italic" font-size="17" fill="#f3eee3">Building intelligent systems.</text>
<text x="21" y="166" font-family="Arial,sans-serif" font-size="14" fill="#c1c9d6">LLMs · RAG · AI Agents</text>
</g></svg>"""
(base / "assets/hero-mobile.svg").write_text(mobile, encoding="utf8")

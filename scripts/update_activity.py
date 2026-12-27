"""Generate an SVG contribution calendar from GitHub's GraphQL API."""

import json
import os
import urllib.request
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "activity.svg"
COLORS = [f"var(--day{i})" for i in range(5)]
STYLE = """<style>
  svg { --paper:#f7f8fa; --ink:#090a0c; --body:#373b41;
        --day0:#e2e5e9; --day1:#a2a7ae; --day2:#72777e; --day3:#41454a; --day4:#090a0c; }
  @media (prefers-color-scheme: dark) {
    svg { --paper:#141619; --ink:#fafafa; --body:#ced1d5;
          --day0:#2b2e33; --day1:#61656b; --day2:#94989e; --day3:#c6c9cd; --day4:#fff; }
  }
  .scan, .shine { opacity: 0; }
  @media (prefers-reduced-motion: no-preference) {
    .scan { animation: scan 2.6s ease-in-out infinite; }
    .shine { animation: sweep 2.4s ease-in-out .25s infinite both; }
  }
  @keyframes scan {
    0% { opacity: 0; transform: translateX(0); }
    14%, 58% { opacity: .26; }
    76%, 100% { opacity: 0; transform: translateX(812px); }
  }
  @keyframes sweep {
    0% { opacity: 0; transform: translateX(-45%); }
    12%, 46% { opacity: .22; }
    64%, 100% { opacity: 0; transform: translateX(145%); }
  }
</style>"""


def tx(
    x, y, value, size=16, color="var(--ink)", weight="400", font="Arial, sans-serif"
):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(value))}</text>'


def render(calendar, mobile=False):
    body = tx(42, 67, "GitHub activity", 44, font="Times New Roman, Times, serif")
    body += tx(42, 100, "Contributions over the past year", 18, "var(--body)")
    days = calendar["weeks"]
    flat = [d for w in days for d in w["contributionDays"]]
    counts = [d["contributionCount"] for d in flat]
    active = sum(n > 0 for n in counts)
    streak = best = 0
    for count in counts:
        streak = streak + 1 if count else 0
        best = max(best, streak)
    for x, value, label in [
        (42, calendar["totalContributions"], "CONTRIBUTIONS"),
        (345, active, "ACTIVE DAYS"),
        (640, best, "LONGEST STREAK (DAYS)"),
    ]:
        body += tx(x, 143, value, 32, weight="700") + tx(
            x, 164, label, 11, "var(--body)", "700"
        )
    if mobile:
        body = tx(22, 42, "GitHub activity", 28, font="Times New Roman, Times, serif")
        body += tx(22, 70, "Past year · " + date.today().isoformat(), 15, "var(--body)")
        for x, value, label in [
            (22, calendar["totalContributions"], "Contributions"),
            (160, active, "Active days"),
            (280, best, "Best streak"),
        ]:
            body += tx(x, 111, value, 27) + tx(x, 135, label, 15, "var(--body)")
        body += '<g transform="translate(-12 75) scale(.42)">'
    spacing = min(16.0, 848 / max(len(days), 1))
    for idx, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        if not mobile:
            body += tx(42, 211 + idx * 15, label, 11, "var(--body)")
    for wk, week in enumerate(days):
        x = 89 + wk * spacing
        for d in week["contributionDays"]:
            y = 198 + d["weekday"] * 15
            n = d["contributionCount"]
            level = (
                0 if n == 0 else 1 if n <= 2 else 2 if n <= 5 else 3 if n <= 10 else 4
            )
            body += f'<rect x="{x:.2f}" y="{y}" width="{min(12, spacing - 2):.2f}" height="12" rx="2" fill="{COLORS[level]}"><title>{escape(d["date"])}: {n} contributions</title></rect>'
    if days:
        body += '<rect class="scan" x="89" y="196" width="30" height="106" rx="4" fill="var(--ink)"/>'
    if mobile:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="225" viewBox="0 0 400 225">'
            f'<title>GitHub contributions</title>{STYLE}'
            f'<defs><linearGradient id="light"><stop stop-color="var(--ink)" stop-opacity="0"/><stop offset=".55" stop-color="var(--ink)"/><stop offset="1" stop-color="var(--ink)" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="bounds"><rect width="400" height="225" rx="12"/></clipPath></defs>'
            f'<g clip-path="url(#bounds)"><rect width="400" height="225" rx="12" fill="var(--paper)"/>'
            f'<g class="shine"><rect transform="skewX(-20)" x="0" width="168" height="225" fill="url(#light)"/></g>'
            f'{body}</g></g></svg>'
        )
    body += tx(
        42,
        338,
        f"Source: GitHub contribution calendar · refreshed {date.today().isoformat()}",
        13,
        "var(--body)",
    )
    body += tx(798, 338, "Less", 11, "var(--body)")
    for i, c in enumerate(COLORS):
        body += f'<rect x="{828 + i * 15}" y="328" width="12" height="12" rx="2" fill="{c}"/>'
    body += tx(911, 338, "More", 11, "var(--body)")
    h = 369
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img" aria-label="GitHub contribution calendar">{STYLE}'
        f'<defs><linearGradient id="light"><stop stop-color="var(--ink)" stop-opacity="0"/><stop offset=".55" stop-color="var(--ink)"/><stop offset="1" stop-color="var(--ink)" stop-opacity="0"/></linearGradient>'
        f'<clipPath id="bounds"><rect width="1000" height="{h}" rx="13"/></clipPath></defs>'
        f'<g clip-path="url(#bounds)"><rect x=".5" y=".5" width="999" height="{h - 1}" rx="13" fill="var(--paper)"/>'
        f'<g class="shine"><rect transform="skewX(-20)" x="0" width="420" height="{h}" fill="url(#light)"/></g>'
        f'{body}</g></svg>'
    )


def fetch():
    token = os.environ["GITHUB_TOKEN"]
    login = os.environ.get("GITHUB_LOGIN", "Harish-385")
    query = """query($login: String!) {user(login: $login) {contributionsCollection {contributionCalendar {totalContributions weeks {contributionDays {date weekday contributionCount}}}}}}"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": login}}).encode(),
        headers={
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
            "User-Agent": "Harish-profile-activity",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError(str(result["errors"]))
    return result["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def write_calendar(calendar):
    if not any(week["contributionDays"] for week in calendar["weeks"]):
        raise ValueError("Empty calendar. Keeping the previous snapshot.")
    desktop = render(calendar)
    mobile = render(calendar, mobile=True)
    OUT.write_text(desktop, encoding="utf-8")
    OUT.with_name("activity-mobile.svg").write_text(mobile, encoding="utf-8")


if __name__ == "__main__":
    write_calendar(fetch())

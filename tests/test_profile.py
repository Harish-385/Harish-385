import unittest
from pathlib import Path
from xml.etree import ElementTree

from scripts.update_activity import render, write_calendar

ROOT = Path(__file__).resolve().parents[1]


class ProfileTests(unittest.TestCase):
    def test_preview_and_assets(self):
        readme = (ROOT / "README.md").read_text(encoding="utf8").strip()
        preview = (ROOT / "preview.html").read_text(encoding="utf8")
        self.assertEqual(preview.split("<main>")[1].split("</main>")[0].strip(), readme)
        profile = ElementTree.fromstring(f"<main>{readme}</main>")
        for picture in profile.iter("picture"):
            self.assertTrue(picture.find("img").get("alt"))
            for tag, attr in [("source", "srcset"), ("img", "src")]:
                path = ROOT / picture.find(tag).get(attr)
                self.assertTrue(ElementTree.parse(path).getroot().tag.endswith("}svg"))

    def test_clickable_cards(self):
        from scripts.build_cards import LINKS, PROJECTS, project, social

        markup = (ROOT / "README.md").read_text(encoding="utf8")
        profile = ElementTree.fromstring(f"<main>{markup}</main>")
        anchors = list(profile.iter("a"))
        for rows, render_card in [(PROJECTS, project), (LINKS, social)]:
            for index, row in enumerate(rows):
                stem = "assets/cards/" + row[0]
                links = [
                    a
                    for a in anchors
                    if a.find("picture/img").get("src") == stem + ".svg"
                ]
                self.assertTrue(links)
                for link in links:
                    self.assertTrue(
                        link.get("href").startswith(("https://", "mailto:"))
                    )
                    self.assertEqual(link.find("picture/img").get("width"), "49%")
                    self.assertEqual(
                        link.find("picture/source").get("srcset"), stem + "-mobile.svg"
                    )
                for suffix in ["", "-mobile"]:
                    path = ROOT / (stem + suffix + ".svg")
                    self.assertEqual(
                        path.read_text(encoding="utf8"),
                        render_card(row, index, bool(suffix)),
                    )

    def test_project_tags_and_timing(self):
        from scripts.build_cards import PROJECTS, TAGS

        for suffix in ["", "-mobile"]:
            delays = []
            for key, *_ in PROJECTS:
                svg = ElementTree.parse(ROOT / "assets/cards" / f"{key}{suffix}.svg")
                labels = [t.text for t in svg.findall(".//{*}text")]
                for tag in TAGS.get(key, ()):
                    self.assertIn(tag, labels)
                style = svg.find("{*}style").text
                delay = style.split(".project .shine { animation-delay: ")[1].split("s;")[0]
                delays.append(float(delay))
            self.assertEqual(delays, sorted(set(delays)))

    def test_streak_across_weeks(self):
        days = [
            {
                "date": f"2026-12-{day}",
                "weekday": (day + 1) % 7,
                "contributionCount": count,
            }
            for day, count in enumerate([0, 1, 2, 4, 0, 1], start=25)
        ]
        calendar = {
            "totalContributions": 8,
            "weeks": [{"contributionDays": days[:2]}, {"contributionDays": days[2:]}],
        }
        for mobile in (False, True):
            svg = ElementTree.fromstring(render(calendar, mobile))
            values = [t.text for t in svg.findall(".//{*}text") if t.text.isdecimal()]
            self.assertEqual(values, ["8", "4", "3"])

    def test_empty_calendar_is_rejected(self):
        with self.assertRaises(ValueError):
            write_calendar({"weeks": []})

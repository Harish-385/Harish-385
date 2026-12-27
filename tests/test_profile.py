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
                delay = style.split(".project .shine { animation-delay: ")[1].split(
                    "s;"
                )[0]
                delays.append(float(delay))
            self.assertEqual(delays, sorted(set(delays)))
            self.assertLess(delays[0], 1)
            self.assertLess(delays[-1], 8)

    def test_project_destinations(self):
        expected = {
            "learn2lead": "https://learn2lead.ramcoad.com/",
            "rit": "https://ritrjpm.ac.in/",
            "mill": "https://github.com/Harish-385/Mill_residue",
            "studymate": "https://github.com/Harish-385/Studymate_AI",
            "bifacial": "https://bifacial.vercel.app/",
            "certora": "https://certora-ai.vercel.app/",
            "toknix": "https://toknix-fr.vercel.app/",
        }
        markup = (ROOT / "README.md").read_text(encoding="utf8")
        profile = ElementTree.fromstring(f"<main>{markup}</main>")
        for key, url in expected.items():
            with self.subTest(project=key):
                image = profile.find(f".//a[@href='{url}']/picture/img")
                self.assertIsNotNone(image)
                self.assertEqual(image.get("src"), f"assets/cards/{key}.svg")
                destination = "REPO" if "github.com/" in url else "LIVE"
                svg = ElementTree.parse(ROOT / image.get("src"))
                self.assertIn(destination, [t.text for t in svg.findall(".//{*}text")])

    def test_self_contained_assets(self):
        markup = (ROOT / "README.md").read_text(encoding="utf8")
        profile = ElementTree.fromstring(f"<main>{markup}</main>")
        for image in profile.iter("img"):
            for suffix in [".svg", "-mobile.svg"]:
                path = ROOT / image.get("src").replace(".svg", suffix)
                with self.subTest(asset=path.name):
                    source = path.read_text(encoding="utf8")
                    self.assertIn("prefers-color-scheme", source)
                    if "animation:" in source:
                        self.assertIn("prefers-reduced-motion", source)
                        self.assertNotIn("32s ", source)
                    for node in ElementTree.fromstring(source).iter():
                        for attr, value in node.attrib.items():
                            if attr.endswith("href"):
                                self.assertTrue(value.startswith(("#", "data:image/")))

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

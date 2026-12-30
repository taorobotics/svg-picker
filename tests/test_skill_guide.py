"""Check that all four READMEs match the independent copy actions on the site."""
import json
from pathlib import Path
import re
import unittest
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]


class Guide(HTMLParser):
    def __init__(self):
        super().__init__()
        self.actions = []
        self.bodies = {}
        self.sources = {}

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "button" and "data-copy" in values:
            self.actions.append(values["data-copy"])
        if tag == "p" and "id" in values:
            self.bodies[values["id"]] = values.get("data-text")
        if values.get("id") == "copyInstall":
            self.hero_prompt = values.get("aria-describedby")
            self.prompt_before_copy = self.hero_prompt in self.bodies
        if values.get("id") == "skillSource":
            self.url = values["href"]
        if values.get("id") == "skillHubSource":
            self.hub_url = values["href"]
        if tag == 'input' and values.get('name') in ('heroSource', 'dialogSource'):
            self.sources.setdefault(values['name'], []).append((values["value"], "checked" in values))


class SkillGuideTests(unittest.TestCase):
    def test_localized_prompts(self):
        guide = Guide()
        guide.feed((ROOT / "docs/index.html").read_text("utf-8"))
        self.assertEqual(guide.hero_prompt, "heroInstallText")
        self.assertTrue(guide.prompt_before_copy)
        self.assertEqual(guide.url, "https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker")
        hub_id = "@user_38743366/taorobotics-svg-picker"
        self.assertEqual(guide.hub_url, "https://skillhub.cn/skills/" + hub_id)
        for group in ("heroSource", "dialogSource"):
            self.assertEqual(guide.sources[group], [("github", True), ("skillhub", False)])
        self.assertEqual(guide.actions, ["installText", "kitText", "pngText", "jsxText"])
        self.assertEqual([guide.bodies[key] for key in guide.actions[1:]],
                         ["kitExample", "pngExample", "jsxExample"])
        data = (ROOT / "docs/languages.js").read_text("utf-8")

        def translations(key):
            return json.loads(re.search(rf"\b{key}\s*[:=]\s*(\[.*\])", data)[1])

        readmes = {"zh-CN": "README.md", "zh-TW": "i18n/README.zh-Hant.md",
                   "en": "i18n/README.en.md", "ja": "i18n/README.ja.md"}
        for index, lang in enumerate(translations("locales")):
            with self.subTest(lang=lang):
                markdown = (ROOT / readmes[lang]).read_text("utf-8")
                section = markdown.split('<a name="install-prompt"></a>')[1].split("\n## ")[1]
                self.assertNotRegex(section, r"<details|\$svg-picker|\$skill-installer|/releases/|\.zip\b")
                install = translations("installPrompt")[index].replace("{url}", guide.url)
                self.assertEqual(len(install.splitlines()), 4)
                self.assertEqual(install.splitlines()[1], guide.url)
                hub = translations("hubPrompt")[index].replace("{id}", hub_id)
                self.assertIn("https://skillhub.cn/install/skillhub.md", hub)
                self.assertIn(hub_id, hub)
                self.assertNotIn("github.com", hub.lower())
                self.assertIn(guide.hub_url, section)
                self.assertIn(translations("skillIntro")[index], section)
                tasks = [translations(guide.bodies[key])[index] for key in guide.actions[1:]]
                prompts = re.findall(r"``text\n(.*?)\n``", section, re.S)
                self.assertEqual(prompts, [install, hub, *tasks])
                for label in ["installStep", "kitStep", "pngStep", "jsxStep"]:
                    self.assertIn("**" + translations(label)[index] + "**", section)
                self.assertNotIn("$svg-picker", markdown)
                self.assertNotIn("$skill-installer", markdown)
                self.assertNotIn("`/svg-picker`", markdown)

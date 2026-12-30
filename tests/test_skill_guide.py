"""Keep the four public install and trial prompts consistent with the website."""
import json
from pathlib import Path
import re
import unittest
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]


class Guide(HTMLParser):
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id") == "skillSource":
            self.url = values["href"]


class SkillGuideTests(unittest.TestCase):
    def test_localized_prompts(self):
        guide = Guide()
        guide.feed((ROOT / "docs/index.html").read_text("utf-8"))
        self.assertEqual(guide.url, "https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker")
        data = (ROOT / "docs/languages.js").read_text("utf-8")

        def translations(key):
            return json.loads(re.search(rf"\b{key}\s*[:=]\s*(\[.*\])", data)[1])

        readmes = {"zh-CN": "README.md", "zh-TW": "i18n/README.zh-Hant.md",
                   "en": "i18n/README.en.md", "ja": "i18n/README.ja.md"}
        for index, lang in enumerate(translations("locales")):
            with self.subTest(lang=lang):
                markdown = (ROOT / readmes[lang]).read_text("utf-8")
                visible = re.sub(r"<details>.*?</details>", "", markdown, flags=re.S)
                install = translations("installPrompt")[index] + "\n" + guide.url
                trial = translations("kitExample")[index]
                prompts = re.findall(r"```text\n(.*?)\n```", visible, re.S)
                self.assertEqual(prompts[:2], [install, trial])
                self.assertNotIn("$svg-picker", visible)
                self.assertNotIn("$skill-installer", visible)
                self.assertNotIn("`/svg-picker`", visible)
                self.assertNotIn("$svg-picker", "\n".join(prompts))
                for platform in ("Codex", "Claude Code", "Cursor", "ChatGPT", "Google Antigravity",
                                 "WorkBuddy", "Claude.ai", "Gemini Apps", translations("doubaoWork")[index]):
                    self.assertRegex(markdown, rf"<details>\s*<summary>[^\n]*{re.escape(platform)}.*</summary>")

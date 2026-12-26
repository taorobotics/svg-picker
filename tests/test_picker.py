"""Offline tests with a small, invented registry and an empty vector shape."""
import io
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "svg-picker" / "scripts"))
import pick


class PickerTests(unittest.TestCase):
    def setUp(self):
        self.index = pick.parse_index(json.dumps([
            {"slug": "wechat", "title": "WeChat", "aliases": None,
             "variants": {"default": "/icons/wechat/default.svg"}},
            {"slug": "sample-brand", "title": "Sample Brand",
             "variants": {"default": "/icons/sample-brand/color.svg",
                          "wordmarkDark": "/icons/sample-brand/wordmark-dark.svg"}},
            {"slug": "sample-tools", "title": "Sample Tools",
             "variants": {"default": "/icons/sample-tools/default.svg"}},
        ]))

    def test_names(self):
        self.assertEqual(pick.resolve("微信", self.index)[0]["slug"], "wechat")
        self.assertEqual(pick.resolve("Sample Brand", self.index)[0]["slug"], "sample-brand")
        row, candidates = pick.resolve("sample", self.index)
        self.assertIsNone(row)
        self.assertEqual(set(candidates), {"sample-tools", "sample-brand"})
        self.assertEqual(pick.resolve("missing", self.index), (None, []))

    def test_batch(self):
        icon = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 5 5"><path d="M1 1h1"/></svg>'
        with TemporaryDirectory() as folder:
            path = Path(folder)
            original = path / "wechat-default.svg"
            original.write_bytes(b"keep")
            argv = ["pick.py", "微信", "WeChat", "Sample Brand", "missing", "--zip", "--out", folder]
            output = io.StringIO()
            with patch.object(pick, "registry", return_value=(self.index, "test")), \
                    patch.object(pick, "fetch", return_value=icon) as fetch, \
                    patch.object(sys, "stdout", output), patch.object(sys, "argv", argv):
                self.assertEqual(pick.main(), 1)
            data = json.loads(output.getvalue())
            self.assertEqual(fetch.call_count, 2)
            self.assertTrue(data["results"][1]["duplicate"])
            self.assertIn("error", data["results"][-1])
            self.assertEqual(original.read_bytes(), b"keep")
            with ZipFile(data["zip"]) as z:
                self.assertEqual(set(z.namelist()), {"wechat-default-2.svg", "sample-brand-default.svg", "sources.json"})
                sources = json.loads(z.read("sources.json"))
                self.assertEqual(len(sources), 2)
                self.assertTrue(sources[1]["source"].endswith("/color.svg"))
                self.assertNotIn(folder, str(sources))

    def test_missing_variant(self):
        argv = ["pick.py", "微信", "--variant", "dark", "--links"]
        output = io.StringIO()
        with patch.object(pick, "registry", return_value=(self.index, "test")), \
                patch.object(pick, "fetch") as fetch, \
                patch.object(sys, "stdout", output), patch.object(sys, "argv", argv):
            self.assertEqual(pick.main(), 1)
        fetch.assert_not_called()
        self.assertEqual(json.loads(output.getvalue())["results"][0]["variants"], ["default"])

    def test_reject_non_icons(self):
        for bad in (b"<html/>", b"<svg><script/></svg>", b'<svg onload="bad"/>',
                    b'<svg><use href="https://example.org/other.svg"/></svg>'):
            with self.assertRaises(ValueError):
                pick.check_svg(bad)


if __name__ == "__main__":
    unittest.main()

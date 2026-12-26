"""Offline tests for regional sources and background-aware exports."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "svg-picker" / "scripts"))
import china
import contrast
import pick

DARK = b'<svg viewBox="0 0 24 24"><circle r="8" cx="12" cy="12" fill="#111"/></svg>'
LIGHT = DARK.replace(b"#111", b"#ffff")
TD = DARK.replace(b"viewBox", b"view-box").replace(b"#111", b"currentColor")
INDEX = pick.parse_index(json.dumps([dict(slug="qwen", title="Qwen", variants={
    v: "/icons/qwen/" + v + ".svg" for v in ("default", "light", "dark")})]))


class ThemeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)

    def run_picker(self, *args):
        buf = io.StringIO()
        argv = ["pick.py", *map(str, args), "--out", str(self.out)]
        with patch.object(sys, "argv", argv), contextlib.redirect_stdout(buf):
            code = pick.main()
        return code, json.loads(buf.getvalue())

    def test_routes(self):
        for q, slug in [("抖音", "douyin"), ("WeChat Pay", "wechatpay"), ("微信小程序", "wechat-miniprogram"),
                        ("微信支付 Logo", "wechatpay"), ("抖音图标", "douyin"),
                        ("企微", "wecom"), ("WeChat Mini Program", "wechat-miniprogram"), ("即梦", "jimeng")]:
            self.assertEqual(pick.default_library(q), "cn")
            self.assertEqual(pick.resolve(q, china.INDEX, "cn")[0]["slug"], slug)
        for q in ("微信", "TikTok", "支付宝", "通义千问"):
            self.assertEqual(pick.default_library(q), "thesvg")
        with patch.object(pick, "fetch") as web:
            code, data = self.run_picker(*[r["title"] for r in china.INDEX.values()], "--library", "cn", "--list")
            self.assertEqual(code, 0)
            self.assertEqual([x["slug"] for x in data["results"]], list(china.INDEX))
            web.assert_not_called()
        with patch.object(pick, "registry", return_value=(INDEX, "fixture")):
            self.assertEqual(self.run_picker("thesvg:微信支付", "--list")[0], 1)
        with self.assertRaises(ValueError):
            china.urls("wechatpay", "/other.svg")

    def test_licenses_and_viewbox(self):
        def load(url, limit):
            return TD if "tdesign" in url else DARK
        with patch.object(pick, "fetch", side_effect=load):
            code, data = self.run_picker("微信支付", "WeChatPay", "即梦", "抖音", "--theme", "dark",
                                         "--preview", "--wall", "--zip", "--size", "128", "--react")
        self.assertEqual(code, 0)
        pay, duplicate, ai, dy = data["results"]
        self.assertTrue(duplicate["duplicate"])
        doc = ET.parse(pay["file"]).getroot()
        self.assertEqual(doc.get("viewBox"), "0 0 24 24")
        self.assertEqual(doc.get("color"), "#ffffff")
        self.assertNotIn("view-box", doc.attrib)
        self.assertTrue(dy["source"].endswith("/logo-horizontal.svg"))
        self.assertEqual(dy["display"]["backplate"], "#ffffff")
        self.assertTrue(ai["source"].endswith("/jimeng-color.svg"))
        with ZipFile(data["zip"]) as z:
            self.assertIn("LICENSE-tdesign.txt", z.namelist())
            self.assertIn("LICENSE-lobe.txt", z.namelist())
            self.assertNotIn("LICENSE-lucide.txt", z.namelist())
            self.assertEqual(len(json.loads(z.read("sources.json"))), 3)
            self.assertNotIn(b"view-box", z.read("CnWechatpayDefault.jsx"))

    def test_theme_and_explicit_variant(self):
        with patch.object(pick, "registry", return_value=(INDEX, "fixture")), \
                patch.object(pick, "fetch", side_effect=lambda url, limit: DARK if "/light." in url else LIGHT):
            for args, expected in [(("--background", "#fafafa"), "light"), (("--theme", "dark"), "dark"),
                                   (("--background", "#08111d"), "dark"), (("--wall",), "light"),
                                   (("--theme", "original", "--wall"), "default"),
                                   (("--variant", "dark", "--background", "#ffffff"), "dark"), ((), "default")]:
                code, d = self.run_picker("通义千问", *args)
                self.assertEqual(code, 0)
                self.assertEqual(d["results"][0]["variant"], expected)
                self.assertTrue(d["results"][0]["source"].endswith("/" + expected + ".svg"))

    def test_only_auto_may_fallback(self):
        def load(url, limit):
            if url.endswith("/light.svg"):
                raise OSError("source down")
            return LIGHT
        with patch.object(pick, "registry", return_value=(INDEX, "fixture")), patch.object(pick, "fetch", side_effect=load):
            code, data = self.run_picker("qwen", "--theme", "light", "--wall")
            self.assertEqual(code, 0)
            item = data["results"][0]
            self.assertIn("warning", item)
            self.assertEqual(item["variant"], "default")
            self.assertEqual(item["display"]["backplate"], "#111827")
            self.assertEqual(self.run_picker("qwen", "--variant", "light")[0], 1)

    def test_local_originals_and_display(self):
        path = self.out / "sample.svg"
        path.write_bytes(LIGHT)
        with patch.object(pick, "fetch") as web:
            code, data = self.run_picker("--input", path, "--background", "#fffafa", "--wall", "--preview")
            web.assert_not_called()
        self.assertEqual(code, 0)
        self.assertEqual(path.read_bytes(), LIGHT)
        self.assertEqual(Path(data["results"][0]["file"]).read_bytes(), LIGHT)
        svg = ET.parse(data["wall_svg"])
        self.assertEqual([n.get("fill") for n in svg.findall("{*}rect")], ["#fffafa", "#111827"])
        _, original = self.run_picker("--input", path, "--wall", "--theme", "original")
        self.assertEqual(len(ET.parse(original["wall_svg"]).findall("{*}rect")), 0)

    def test_fallback_estimator(self):
        with patch.object(contrast.artwork, "raster", side_effect=ValueError("no renderer")):
            self.assertEqual(contrast.backing(contrast.sample(LIGHT), "#ffffff"), "#111827")
            self.assertIsNone(contrast.backing(contrast.sample(DARK), "#ffffff"))
            self.assertEqual(contrast.backing(contrast.sample(DARK), "#121317"), "#ffffff")


if __name__ == "__main__":
    unittest.main()

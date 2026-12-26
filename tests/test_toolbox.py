"""Offline workflow tests. Install requirements.txt to include binary formats."""
import contextlib
import io
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "svg-picker" / "scripts"))
import artwork
import deliver
import pick

WIDE = b"""<svg xmlns="http://www.w3.org/2000/svg" width="60" height="20">
    <!-- remove this -->
    <path   fill="#222"   d="M  0  0 L  60  20" stroke="red" />
</svg>"""


class ToolboxTests(unittest.TestCase):
    def call(self, *arguments):
        buf = io.StringIO()
        with patch.object(sys, "argv", ["pick.py", *map(str, arguments)]), contextlib.redirect_stdout(buf):
            code = pick.main()
        return code, json.loads(buf.getvalue())

    def test_multi_library(self):
        brand = pick.parse_index('[{"slug":"wechat","title":"WeChat","variants":{"default":"/icons/wechat/default.svg"}}]')
        simple = pick.external_index("simple", '[{"slug":"wechat","title":"WeChat"}]')
        lucide = pick.external_index("lucide", '{"camera":["photo","lens"]}')
        indexes = {"thesvg": brand, "simple": simple, "lucide": lucide, "cn": pick.china.INDEX}
        with patch.object(pick, "registry", side_effect=lambda refresh, provider="thesvg": (indexes[provider], "fixture")):
            code, data = self.call("微信", "相机", "--search")
            self.assertEqual(code, 0)
            self.assertEqual([len(x["matches"]) for x in data["results"]], [1, 1, 0, 4, 0, 0, 1, 0])
            self.assertEqual(data["results"][6]["matches"][0]["slug"], "camera")
            sample = WIDE.replace(b'<svg ', b'<svg viewBox="0 0 60 20" ')
            with tempfile.TemporaryDirectory() as d, patch.object(pick, "fetch", return_value=sample) as fetch:
                code, data = self.call("微信", "相机", "--search", "--limit", "1", "--preview", "--out", d)
                self.assertEqual(code, 0)
                self.assertEqual(fetch.call_count, 4)
                self.assertTrue(Path(data["preview"]).is_file())
            with tempfile.TemporaryDirectory() as d, patch.object(pick, "fetch", return_value=WIDE):
                code, data = self.call("微信", "simple:微信", "lucide:相机", "--zip", "--preview", "--out", d)
                self.assertEqual(code, 0)
                with ZipFile(data["zip"]) as z:
                    self.assertIn("LICENSE-lucide.txt", z.namelist())
                    self.assertIn("wechat-default.svg", z.namelist())
                    self.assertIn("simple-wechat-default.svg", z.namelist())
                    self.assertEqual(len(json.loads(z.read("sources.json"))), 3)

    def test_fallback(self):
        rows = pick.external_index("simple", '[{"slug":"sample","title":"Sample","aliases":{"loc":{"zh":"示例"}}}]')
        self.assertEqual(pick.resolve("示例", rows, "simple")[0]["slug"], "sample")
        item = {"library": "simple"}
        with patch.object(pick, "fetch", side_effect=[OSError("offline"), WIDE]):
            self.assertEqual(pick.get_one((item, "/icons/sample.svg")), WIDE)
            self.assertIn("raw.githubusercontent.com", item["source"])

    def test_recursive_local_does_not_mutate(self):
        with tempfile.TemporaryDirectory() as d, patch.object(pick, "fetch") as network:
            base = Path(d)
            out = base / "out"
            (base / "more").mkdir()
            out.mkdir()
            for f in [base / "shape.svg", base / "more/shape.svg", out / "previous.svg"]:
                f.write_bytes(WIDE)
            (base / "bad.svg").write_bytes(b"<html/>")
            code, data = self.call("--input", base, "--recursive", "--out", out, "--size", "128", "--compress",
                                   "--react", "--preview", "--wall", "--zip")
            self.assertEqual(code, 1)
            network.assert_not_called()
            self.assertEqual((base / "shape.svg").read_bytes(), WIDE)
            self.assertEqual(len(data["results"]), 3)
            self.assertTrue(any("error" in r for r in data["results"]))
            with ZipFile(data["zip"]) as z:
                for name in ["shape.svg", "shape-2.svg", "Shape.jsx", "Shape2.jsx", "preview.html", "logo-wall.svg"]:
                    self.assertIn(name, z.namelist())
                self.assertNotIn("previous.svg", z.namelist())
                self.assertNotIn(str(base).encode(), z.read("sources.json"))
                self.assertNotIn(str(base).encode(), z.read("preview.html"))

    def test_sizes_and_compression(self):
        doc = ET.fromstring(artwork.resize(WIDE, artwork.dimensions("128x64")))
        self.assertEqual((doc.get("width"), doc.get("height")), ("128", "64"))
        self.assertEqual(doc.get("viewBox"), "0 0 60 20")
        self.assertEqual(doc.get("preserveAspectRatio"), "xMidYMid meet")
        self.assertLess(len(artwork.compact(WIDE)), len(WIDE))
        protected = b'<!-- @license demo --><svg><text>hello   world</text></svg>'
        self.assertEqual(artwork.compact(protected), protected)
        with self.assertRaises(ValueError):
            artwork.dimensions("0x128")
        with self.assertRaises(ValueError):
            artwork.resize(b"<svg/>", (32, 32))

    def test_component(self):
        g = b'<svg viewBox="0 0 20 20"><defs><linearGradient id="p"/></defs><path fill="url(#p)" stroke-width="2" class="a"/></svg>'
        component = artwork.jsx(g, "Demo")
        self.assertIn(b"React.useId()", component)
        self.assertIn(b"strokeWidth=", component)
        self.assertIn(b"className=", component)
        self.assertIn(b'"url(#" + uid', component)
        self.assertIn(b"{...props}", component)
        self.assertNotIn(b"dangerouslySetInnerHTML", component)
        with self.assertRaises(ValueError):
            artwork.jsx(b"<svg><style>path {fill: red}</style></svg>", "Foo")

    def test_gallery_names(self):
        name = "</script><script>not-an-instruction</script>"
        page = deliver.preview([{"title": name}], "").decode()
        self.assertNotIn(name, page)
        self.assertIn(r"\u003c/script", page)
        self.assertNotIn("/*__DATA__*/null", page)

    def test_wall(self):
        raw, dims = artwork.wall([("X & Y", WIDE)] * 3, 2, (90, 60), 10)
        self.assertEqual(dims, (210, 150))
        cells = ET.fromstring(raw).findall("{http://www.w3.org/2000/svg}image")
        self.assertEqual(len(cells), 3)
        self.assertEqual(cells[-1].get("x"), "60")
        self.assertIn(b"data:image/svg+xml;base64,", raw)
        with self.assertRaises(ValueError):
            artwork.wall([("S", WIDE)], background="unknown")

    def test_raster(self):
        try:
            artwork.loader()
        except ValueError:
            self.skipTest("optional renderer not installed")
        png = artwork.raster(WIDE, (512, 512))
        self.assertEqual(struct.unpack(">II", png[16:24]), (512, 512))
        self.assertEqual(png[25], 6)
        ico = artwork.favicon(WIDE)
        self.assertEqual(struct.unpack("<HHH", ico[:6]), (0, 1, 7))
        for idx, size in enumerate(artwork.ICO_SIZES):
            entry = ico[6 + idx * 16:22 + idx * 16]
            n, _, _, _, _, _, length, offset = struct.unpack("<BBBBHHII", entry)
            self.assertEqual(n or 256, size)
            frame = ico[offset:offset+length]
            self.assertEqual(frame[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(struct.unpack(">II", frame[16:24]), (size, size))


if __name__ == "__main__":
    unittest.main()

"""Outline the four READMEs' section labels. Run with Python 3.10+ and fonttools.

    python tools/build_headings.py FONT_DIR

Use Manrope.ttf from tools/build_fonts.py and the three SourceHanSansXX-Heavy.otf
files from adobe-fonts/source-han-sans@a4f7cf94edfb9d7ffbdfc4841de276358bd7e0f2
(SubsetOTF/{CN,TW,JP}). Only the finished artwork belongs in the repository.
The alt attributes on the README headings are the source of the localized text.
"""
import argparse
from hashlib import sha256
from html import escape, unescape
from math import ceil
from pathlib import Path
import re

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / ".github/readme/headings"
FONTS = {
    "en": ("Manrope.ttf", "3ae11c49db0455a3cc33e37d380f20fdb8c7f8b41dc07625c177e3d87a9d6ae6"),
    "zh": ("SourceHanSansCN-Heavy.otf", "88c749b0a54a0800124ded6544e399302ed224aa49992ea364b88769f825c54c"),
    "zh-Hant": ("SourceHanSansTW-Heavy.otf", "900052e8df80581136bfbecd84cf7dede7c629b57711658974a1724c69b10957"),
    "ja": ("SourceHanSansJP-Heavy.otf", "f875de9c62ace2082b90ab1da940f3e8ceffa933f500e49d205cb74e6e5d03bb"),
}
ICONS = {
    "sponsors": "M12 21 4 13C-2 6 6-1 12 6C18-1 26 6 20 13Z",
    "library": "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z",
    "install-skill": "M12 2v13m-5-5 5 5 5-5M3 15v4q0 2 2 2h14q2 0 2-2v-4",
    "prompts": "M3 12Q11 11 12 3Q13 11 21 12Q13 13 12 21Q11 13 3 12ZM19 2v4m-2-2h4M5 17v4m-2-2h4",
    "cli": "m4 5 7 7-7 7m10-1h7",
    "help": "M21 11a9 9 0 1 0-18 0v6h4v-7H3m18 0h-4v7h4zm0 7q0 4-6 4h-3",
    "licenses": "m12 2 8 3v6q0 7-8 11-8-4-8-11V5Zm-4 9 3 3 5-5",
    "contact": "M21 11a9 8 0 0 1-12 7.55L3 21l1.65-5.4A9 8 0 1 1 21 11ZM8 11h.1m3.9 0h.1m3.9 0h.1",
    "support": "M3 8h18v5H3ZM5 13v8h14v-8M12 8v13M12 8C3 8 4 2 7 2Q10 2 12 8C21 8 20 2 17 2Q14 2 12 8Z",
}


def number(value):
    return f"{value:.2f}".rstrip("0").rstrip(".") or "0"


def font_data(font, latin):
    glyphs = font.getGlyphSet(location={"wght": 800} if latin else None)
    cmap = font.getBestCmap()
    scale = (25 if latin else 23) / font["head"].unitsPerEm
    return glyphs, cmap, scale


def heading(local, english, key, title):
    pen = SVGPathPen(None, ntos=number)
    x = 47
    for char in title:
        latin = char.isascii()
        glyphs, cmap, scale = english if latin else local
        glyph = glyphs[cmap[ord(char)]]
        glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, 31 if latin else 30)))
        x += glyph.width * scale - (0.68 if latin else 0.35)
    width = ceil(x + 3)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="44" viewBox="0 0 {width} 44" role="img" aria-labelledby="title">
  <title id="title">{escape(title)}</title>
  <style>.ink{{fill:#1b1b1e}}@media(prefers-color-scheme:dark){{.ink{{fill:#f6f6f8}}}}</style>
  <rect y="5" width="34" height="34" rx="10" fill="#ffcf28"/>
  <path transform="translate(6 11) scale(.92)" d="{ICONS[key]}" fill="none" stroke="#1b1b1e" stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round"/>
  <path class="ink" d="{pen.getCommands()}"/>
</svg>
"""


def build(directory):
    # Latin words such as "SVG Picker Skill" use Manrope in every locale.
    faces = {}
    for locale, (filename, checksum) in FONTS.items():
        path = directory / filename
        if sha256(path.read_bytes()).hexdigest() != checksum:
            raise ValueError(f"Unexpected {filename}, check the pinned font revision")
        faces[locale] = font_data(TTFont(path), locale == "en")
    for locale, local in faces.items():
        readme = ROOT / ("README.md" if locale == "zh" else f"i18n/README.{locale}.md")
        pattern = rf'^## .*?/headings/{locale}/([a-z-]+)\.svg" alt="([^"]+)"'
        headings = re.findall(pattern, readme.read_text("utf-8"), re.M)
        if [key for key, _ in headings] != list(ICONS):
            raise ValueError(f"Check the section images in {readme}")
        dest = ASSETS / locale
        dest.mkdir(parents=True, exist_ok=True)
        for key, title in headings:
            svg = heading(local, faces["en"], key, unescape(title))
            (dest / f"{key}.svg").write_bytes(svg.encode("utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("font_dir", type=Path)
    build(parser.parse_args().font_dir)

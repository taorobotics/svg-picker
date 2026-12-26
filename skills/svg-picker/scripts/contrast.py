"""Choose a theme for the actual background. Backplates are display-only."""
from collections import Counter
import io
import re
from xml.etree import ElementTree as ET

import artwork

SURFACES = {"light": "#ffffff", "dark": "#111827"}


def target(mode, background, wall):
    if mode == "original":
        return None
    if mode in SURFACES:
        return SURFACES[mode]
    if background != "transparent":
        return background
    return SURFACES["light"] if wall else None


def rgb(value):
    value = value.lstrip("#")
    if len(value) in (3, 4):
        value = "".join(x * 2 for x in value)
    return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))


def luminance(color):
    def linear(n):
        v = n / 255
        return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return sum(w * linear(v) for w, v in zip((.2126, .7152, .0722), color))


def theme(background):
    return "dark" if luminance(rgb(background)) < .18 else "light"


def foreground(item, raw, target_color):
    # Only set the inherited color on known themeable glyphs, never on local or fixed brand art.
    if not target_color or theme(target_color) != "dark":
        return raw
    if item.get("attribution") != "tdesign" and item["library"] != "lucide":
        return raw
    if b"currentColor" not in raw or artwork.document(raw).get("color"):
        return raw
    item["color"] = "#ffffff"
    return re.sub(rb"<svg(?=\s)", b'<svg color="#ffffff"', raw, count=1)


def estimate(raw):
    """Conservative fallback for flat fills when optional raster libraries are unavailable."""
    fills = Counter()
    names = {"black": "#000", "white": "#fff", "currentcolor": "#000"}
    def walk(node, inherited, color):
        tag = node.tag.split("}")[-1]
        if tag in {"defs", "clipPath", "mask", "symbol", "pattern", "metadata", "title"}:
            return
        color = node.get("color", color)
        fill = node.get("fill", inherited)
        if tag in {"path", "circle", "ellipse", "rect", "polygon", "polyline", "line", "use", "text"}:
            for paint in (fill, node.get("stroke", "none")):
                paint = color if paint.lower() == "currentcolor" else paint.lower()
                paint = names.get(paint, paint)
                if re.fullmatch(r"#(?:[\da-fA-F]{3,4}|[\da-fA-F]{6}|[\da-fA-F]{8})", paint):
                    fills[luminance(rgb(paint))] += 1
        for child in node:
            walk(child, fill, color)
    walk(ET.fromstring(raw), "#000", "#000")
    return fills


def sample(raw):
    """Measure visible paint, not the transparent bounding box or colors inside unused defs."""
    try:
        png = artwork.raster(raw, (64, 64))
        from PIL import Image
        with Image.open(io.BytesIO(png)) as image:
            colors = image.convert("RGBA").getcolors(4096)
    except (ValueError, OSError, ImportError):
        return estimate(raw)
    fills = Counter()
    for count, (r, g, b, alpha) in colors:
        if alpha >= 48:
            fills[luminance((r, g, b))] += count * alpha
    return fills or estimate(raw)


def backing(fills, background):
    if not fills:
        return None
    def legible(color):
        bg = luminance(rgb(color))
        return sum(weight for lum, weight in fills.items() if
                   (max(lum, bg) + .05) / (min(lum, bg) + .05) >= 1.55) / sum(fills.values())
    current = legible(background)
    # Reserve plates for marks that mostly disappear. Light details alone are normal.
    if current >= .5:
        return None
    best = max(SURFACES.values(), key=legible)
    return best if legible(best) > current + .1 else None

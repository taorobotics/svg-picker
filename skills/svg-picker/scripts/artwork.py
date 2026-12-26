"""Local transforms for static SVGs. Only PNG and ICO output needs resvg-py."""
import base64
import html
import json
import math
from pathlib import Path
import re
import struct
import sys
import xml.etree.ElementTree as ET

SVG = "http://www.w3.org/2000/svg"
XLINK = "http://www.w3.org/1999/xlink"
ET.register_namespace("", SVG)
ET.register_namespace("xlink", XLINK)
ICO_SIZES = (16, 24, 32, 48, 64, 128, 256)


def dimensions(value):
    if not re.fullmatch(r"[0-9]{1,4}(?:[xX×][0-9]{1,4})?", value):
        raise ValueError("Use --size 512 or --size 320x180")
    nums = [int(v) for v in re.split("[xX×]", value)]
    if not all(1 <= v <= 4096 for v in nums):
        raise ValueError("Dimensions must be 1 to 4096 px")
    return nums[0], nums[-1]


def document(raw):
    root = ET.fromstring(raw.decode("utf-8-sig"))
    if root.tag == "svg":
        root.set("xmlns", SVG)
    return root


def resize(raw, size):
    doc = document(raw)
    if not doc.get("viewBox"):
        dims = []
        for attr in ("width", "height"):
            number = re.fullmatch(r"\s*(\d+(?:\.\d+)?)(?:px)?\s*", doc.get(attr, ""))
            if not number or not float(number[1]) > 0:
                raise ValueError("A viewBox or positive original pixel dimensions are required")
            dims.append(number[1])
        doc.set("viewBox", "0 0 " + " ".join(dims))
    box = [float(n) for n in re.split(r"[\s,]+", doc.get("viewBox").strip())]
    if len(box) != 4 or not all(math.isfinite(x) for x in box) or min(box[2:]) <= 0:
        raise ValueError("Invalid viewBox")
    doc.set("width", str(size[0]))
    doc.set("height", str(size[1]))
    doc.set("preserveAspectRatio", "xMidYMid meet")
    if "style" in doc.attrib:
        styles = [s for s in doc.attrib["style"].split(";") if not re.match(r"^\s*(width|height)\s*:", s, re.I)]
        doc.set("style", ";".join(styles))
    credits = [c for c in re.findall(r"<!--.*?-->", raw.decode("utf-8-sig"), re.S)
               if re.search(r"licen[cs]e|copyright|spdx|©|attribution", c, re.I)]
    return "".join(credits).encode() + ET.tostring(doc, encoding="utf-8")


def _compact_path(match):
    # Remove separators adjacent to commands. Do not round coordinates or touch arc flags.
    prefix, quote, d = match[1], match[2], match[3]
    d = re.sub(r"[\s,]*([MmZzLlHhVvCcSsQqTtAa])[\s,]*", r"\1", d)
    d = re.sub(r"[\s,]+", " ", d.strip())
    return prefix + quote + d + quote


def compact(raw):
    """Conservative lexical cleanup with no geometry approximation."""
    text = raw.decode("utf-8-sig")
    if "<![CDATA[" in text or re.search(r"<(?:[\w-]+:)?style\b", text):
        return raw
    text = re.sub(r"<!--(.*?)-->", lambda m: m[0] if re.search(
        r"licen[cs]e|copyright|spdx|©|attribution", m[1], re.I) else "", text, flags=re.S)
    if not re.search(r"<(?:[\w-]+:)?(?:text|textPath|tspan|metadata)\b|xml:space", text):
        text = re.sub(r">\s+<", "><", text)
        text = re.sub(r"""(<path\b[^<>]*?\sd\s*=\s*)(["'])([-+0-9,.a-zA-Z\s]+)\2""", _compact_path, text)
        text = re.sub(r"<[A-Za-z][^<>]*>",
                      lambda m: re.sub(r"""("[^"]*"|'[^']*')|(\s+)""",
                                       lambda p: p[1] or " ", m[0]).replace(" />", "/>"), text)
    if "<!--" in text and re.search(r"<!--[^>]*<", text):
        return raw
    candidate = text.strip().encode()
    try:
        ET.fromstring(candidate)
    except ET.ParseError:
        return raw
    return candidate if len(candidate) < len(raw) else raw


def loader():
    # A private target install avoids changing the system interpreter.
    local = Path(__file__).resolve().parents[1] / ".runtime"
    if local.is_dir() and str(local) not in sys.path:
        sys.path.insert(0, str(local))
    try:
        import resvg_py
        return resvg_py
    except ImportError as error:
        raise ValueError("PNG/ICO requires Python 3.10+ and resvg-py. See requirements.txt.") from error


def raster(raw, size, already_sized=False):
    svg = raw if already_sized else resize(raw, size)
    mod = loader()
    try:
        data = mod.svg_to_bytes(svg_string=svg.decode("utf-8-sig"),
                                skip_system_fonts=b"<text" not in svg)
    except Exception as exc:
        raise ValueError(f"PNG rendering failed: {exc}") from exc
    if data[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II", data[16:24]) != size:
        raise ValueError("PNG rasterizer returned unexpected dimensions")
    return data


def favicon(raw):
    frames = [raster(raw, (n, n)) for n in ICO_SIZES]
    entries = [struct.pack("<HHH", 0, 1, len(frames))]
    offset = 6 + 16 * len(frames)
    for n, frame in zip(ICO_SIZES, frames):
        entries.append(struct.pack("<BBBBHHII", n % 256, n % 256, 0, 0, 1, 32, len(frame), offset))
        offset += len(frame)
    return b"".join(entries + frames)


def data_uri(raw):
    return "data:image/svg+xml;base64," + base64.b64encode(raw).decode("ascii")


def wall(assets, columns=0, cell=(248, 156), gap=24, background="transparent", plates=None):
    """Separate image documents avoid CSS and SVG ID collisions between brands."""
    if not assets:
        raise ValueError("No icons for the wall")
    if not re.fullmatch(r"transparent|#[0-9a-fA-F]{6}", background):
        raise ValueError("Use transparent or a six-digit hex color for --background")
    cols = min(len(assets), columns or math.ceil(math.sqrt(len(assets))))
    rows = math.ceil(len(assets) / cols)
    cw, ch = cell
    w, h = cols * (cw + gap) + gap, rows * (ch + gap) + gap
    if cols < 1 or gap < 0 or w * h > 32_000_000 or max(w, h) > 16384:
        raise ValueError("Wall exceeds limits. Reduce cell size, gap or batch size.")
    parts = [f'<svg xmlns="{SVG}" xmlns:xlink="{XLINK}" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    if background != "transparent":
        parts.append(f'<rect width="{w}" height="{h}" fill="{background}"/>')
    for i, (title, raw) in enumerate(assets):
        row, col = divmod(i, cols)
        remaining = min(cols, len(assets) - row * cols)
        x = gap + col * (cw + gap) + (cols - remaining) * (cw + gap) // 2
        y = gap + row * (ch + gap)
        plate = plates[i] if plates else None
        pad = min(cw, ch) // 9 if plate else 0
        if plate:
            parts.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="{pad}" fill="{plate}"/>')
        iw, ih = cw - 2 * pad, ch - 2 * pad
        icon = data_uri(resize(raw, (iw, ih)))
        parts.append(f'<defs><clipPath id="cell-{i}"><rect x="{x+pad}" y="{y+pad}" width="{iw}" height="{ih}"/></clipPath></defs>'
                     f'<image x="{x+pad}" y="{y+pad}" width="{iw}" height="{ih}" clip-path="url(#cell-{i})" xlink:href="{icon}">'
                     f'<title>{html.escape(title)}</title></image>')
    return "\n".join(parts + ["</svg>"]).encode(), (w, h)


def pascal(name):
    words = re.findall(r"[a-zA-Z0-9]+", name)
    clean = "".join(w[0].upper() + w[1:] for w in words)
    return ("Icon" if not clean or clean[0].isdigit() else "") + clean


def camel(k):
    if k.startswith(("data-", "aria-", "--")):
        return k
    return re.sub(r"-([a-z])", lambda m: m[1].upper(), k)


def jsx(raw, component):
    """Generate standalone JSX, never inject raw HTML. Scope paint servers to each mount."""
    root = document(raw)
    ids = {el.get("id") for el in root.iter() if el.get("id")}
    if any(el.tag.split("}")[-1] == "style" for el in root.iter()):
        raise ValueError("React conversion requires inline styles. Export this SVG without a style block.")
    def quoted(value):
        return json.dumps(value, ensure_ascii=True).replace("<", r"\u003c").replace(">", r"\u003e")

    def attr_value(value, attr):
        if attr == "id" and value in ids:
            return "uid + " + quoted("-" + value)
        if attr in ("href", "xlinkHref") and value.startswith("#") and value[1:] in ids:
            return '"#" + uid + ' + quoted("-" + value[1:])
        if attr in ("aria-labelledby", "aria-describedby"):
            vals = [("uid + " + quoted("-" + i)) if i in ids else quoted(i) for i in value.split()]
            return ' + " " + '.join(vals) or '""'
        pos, pieces = 0, []
        for match in re.finditer(r"""url\(\s*['"]?#([^)"'\s]+)['"]?\s*\)""", value):
            if match[1] not in ids:
                continue
            pieces.extend([quoted(value[pos:match.start()] + "url(#"), "uid", quoted("-" + match[1] + ")")])
            pos = match.end()
        if pos < len(value) or not pieces:
            pieces.append(quoted(value[pos:]))
        return " + ".join(pieces)

    def node(el):
        tag = el.tag.split("}")[-1]
        if not re.fullmatch("[a-z][a-zA-Z0-9]*", tag):
            raise ValueError("Unsupported JSX element " + tag)
        fields = []
        for k, v in el.attrib.items():
            k = {f"{{{XLINK}}}href": "xlinkHref", "{http://www.w3.org/XML/1998/namespace}space": "xmlSpace",
                 "class": "className", "tabindex": "tabIndex", "for": "htmlFor"}.get(k, camel(k))
            if not re.fullmatch(r"[A-Za-z][a-zA-Z0-9_-]*", k) or k.lower() in ("ref", "key", "dangerouslysetinnerhtml"):
                raise ValueError("Unsupported JSX attribute " + k)
            if k == "style":
                styles = []
                for decl in filter(str.strip, v.split(";")):
                    name, sep, val = decl.partition(":")
                    if not sep:
                        raise ValueError("Unsupported inline CSS")
                    styles.append(quoted(camel(name.strip())) + ": " + attr_value(val.strip(), k))
                value = "{" + ", ".join(styles) + "}"
            else:
                value = attr_value(v, k)
            fields.append(" " + k + "={" + value + "}")
        if el is root:
            if "width" not in el.attrib:
                fields.append(' width="1em"')
            if "height" not in el.attrib:
                fields.append(' height="1em"')
            fields.append(" {...props}")
        def literal(text):
            return "{" + quoted(text) + "}" if text and (text.strip() or tag in ("text", "tspan", "textPath")) else ""
        inner = literal(el.text) + "".join(node(child) + literal(child.tail) for child in el)
        return "<" + tag + "".join(fields) + (">" + inner + "</" + tag + ">" if inner else " />")
    code = ['import * as React from "react";', "", f"export default function {component}(props) {{"]
    if ids:
        code.append("  const uid = React.useId();")
    code += ["  return (", "    " + node(root), "  );", "}", ""]
    return "\n".join(code).encode()

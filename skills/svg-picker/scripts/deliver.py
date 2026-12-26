"""Build an export set and a portable manifest. No local absolute paths in public files."""
import io
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

import artwork
import contrast


def preview(records, credits, background="#ffffff", auto=True):
    template = Path(__file__).with_name("gallery.html").read_text(encoding="utf-8")
    content = {"icons": records, "credits": credits, "background": background, "auto": auto}
    data = json.dumps(content, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")
    return template.replace("/*__DATA__*/null", data).encode()


def export(args, result, loaded, writer):
    manifest, cards, paths, wall_items = [], [], [], []
    used_names, components = set(), {"react"}
    credits, plates = {}, []
    background = args.background if args.background != "transparent" else args.target or "#ffffff"

    def save(stem, suffix, data):
        path = writer(args.out, stem, suffix, data)
        paths.append(path)
        return path

    def record(name, path):
        result[name] = str(path)

    for item, stem, source in loaded:
        item["exports"] = {}
        base = stem
        n = 1
        while stem.casefold() in used_names:
            n += 1
            stem = f"{base}-{n}"
        used_names.add(stem.casefold())
        try:
            if not args.variant:
                source = contrast.foreground(item, source, args.target)
            raw = artwork.resize(source, args.size) if args.size else source
            if args.compress:
                packed = artwork.compact(raw)
                item["compression"] = {"before": len(raw), "after": len(packed), "saved": len(raw) - len(packed)}
                raw = packed
            svg = save(stem, ".svg", raw)
        except (ValueError, RecursionError, OSError) as exc:
            item["error"] = str(exc)
            continue
        item["file"] = str(svg)
        item["exports"]["svg"] = str(svg)
        notice = "lucide" if item["library"] == "lucide" else item.get("attribution")
        if notice:
            item["attribution"] = notice
            if notice not in credits:
                name = "LICENSE-" + notice
                credits[notice] = Path(__file__).with_name(name + ".txt").read_text(encoding="utf-8")
                record(notice + "_notice", save(name, ".txt", credits[notice].encode()))
        fills = contrast.sample(source) if args.preview or (args.theme != "original" and (args.wall or args.target)) else {}
        if args.theme != "original" and (args.preview or args.wall or args.target):
            plate = contrast.backing(fills, background)
            item["display"] = {"background": background, "backplate": plate}
            if plate:
                item["display"]["note"] = "Low contrast. Use this backing in layouts. Single assets stay unchanged."
        slug = svg.stem
        if args.png:
            try:
                record_path = save(slug, ".png", artwork.raster(source, args.size or (512, 512)))
                item["exports"]["png"] = str(record_path)
            except (ValueError, OSError) as exc:
                item.setdefault("errors", {})["png"] = str(exc)
        if args.ico:
            try:
                filename = "favicon" if len(loaded) == 1 else slug
                ico = save(filename, ".ico", artwork.favicon(source))
                item["exports"]["ico"] = str(ico)
            except (ValueError, OSError) as exc:
                item.setdefault("errors", {})["ico"] = str(exc)
        if args.react:
            try:
                name = artwork.pascal(slug)
                base = name
                n = 1
                while name.casefold() in components:
                    n += 1
                    name = base + str(n)
                components.add(name.casefold())
                jsx = save(name, ".jsx", artwork.jsx(raw, name))
                item["exports"]["jsx"] = str(jsx)
            except (ValueError, OSError, RecursionError) as exc:
                item.setdefault("errors", {})["jsx"] = str(exc)
        public = {k: item.get(k) for k in ["title", "slug", "library", "variant", "source", "page", "license", "guidelines"]}
        public.update({k: item[k] for k in ("attribution", "color", "display", "warning") if k in item})
        public.update(file=svg.name, exports={k: Path(p).name for k, p in item["exports"].items()})
        if args.compress:
            public["compression"] = item["compression"]
        manifest.append(public)
        if args.preview:
            surfaces = {"": "#f8faff", "dark": "#192338", "target": background}
            backing = {k: contrast.backing(fills, v) for k, v in surfaces.items()}
            cards.append(dict(public, uri=artwork.data_uri(raw), keywords=item.get("keywords", []), backing=backing))
        if args.wall:
            wall_items.append((item["title"], source))
            plates.append(item.get("display", {}).get("backplate"))
    if not manifest:
        return
    if args.wall:
        try:
            wall_svg, dims = artwork.wall(wall_items, args.columns, args.cell, args.gap, args.background, plates)
            record("wall_svg", save("logo-wall", ".svg", wall_svg))
            if args.png:
                record("wall_png", save("logo-wall", ".png", artwork.raster(wall_svg, dims, True)))
        except (ValueError, OSError) as exc:
            result.setdefault("errors", {})["wall"] = str(exc)
    if args.preview:
        record("preview", save("preview", ".html", preview(cards, credits, background, args.theme != "original")))
    public_bytes = json.dumps(manifest, ensure_ascii=False, indent=2).encode("utf-8")
    if args.preview or args.wall or args.png or args.react or args.ico or args.compress or args.size or args.target or any(
            r["library"] == "cn" for r in manifest):
        record("manifest", writer(args.out, "sources", ".json", public_bytes))
    if args.zip:
        buff = io.BytesIO()
        with ZipFile(buff, "w", ZIP_DEFLATED) as z:
            for path in dict.fromkeys(paths):
                z.write(path, arcname=path.name)
            z.writestr("sources.json", public_bytes)
        record("zip", writer(args.out, "brand-icons", ".zip", buff.getvalue()))

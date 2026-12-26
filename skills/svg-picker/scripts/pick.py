"""SVG Picker 2.1. Download public icons or process files locally."""
import argparse
import concurrent.futures
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
import unicodedata
from urllib.request import Request, build_opener, HTTPRedirectHandler
from xml.etree import ElementTree as ET
import artwork
import china
import contrast
import deliver

CDN = "https://cdn.jsdelivr.net/gh/glincker/thesvg@main"
SITE = "https://thesvg.org"
RAW = "https://raw.githubusercontent.com/glincker/thesvg/main"
SOURCES = (SITE + "/api/icons-full.json", CDN + "/src/data/icons.json", RAW + "/src/data/icons.json")
CACHE = Path.home() / ".cache" / "svg-picker" / "registry-v1.json"
SLUG = re.compile(r"[a-z0-9][a-z0-9_-]{0,150}")
PATH = re.compile(r"/icons/[a-z0-9][a-z0-9_-]{0,150}/[A-Za-z0-9_-]{1,100}\.svg")
VARIANT = re.compile(r"[a-zA-Z0-9_-]{1,64}")


def key(s):
    return re.sub(r"[\s_.\-]+", "", unicodedata.normalize("NFKC", s).casefold())


def query_name(name):
    # Only Chinese name suffixes, so English slugs ending in 'logo' are not changed.
    if re.search(r"[一-鿿]", name):
        return re.sub(r"\s*(?:logo|图标|标志)\s*$", "", name, flags=re.I) or name
    return name


ALIASES = {key(k): v for k, v in json.loads(Path(__file__).with_name("aliases.json").read_text("utf-8")).items()}


class DirectOnly(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("unexpected redirect")


def fetch(url, limit):
    request = Request(url, headers={"User-Agent": "SVG-Picker/2.1"})
    with build_opener(DirectOnly()).open(request, timeout=15) as response:
        payload = response.read(limit + 1)
    if not payload or len(payload) > limit:
        raise ValueError("unexpected response size")
    return payload


def parse_index(data):
    rows = json.loads(data)
    if not isinstance(rows, list):
        raise ValueError("unexpected catalog format")
    index = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("slug"), str):
            continue
        if not SLUG.fullmatch(row["slug"]) or not isinstance(row.get("title"), str):
            continue
        if not isinstance(row.get("variants"), dict) or "default" not in row["variants"]:
            continue
        if not isinstance(row.get("aliases"), list):
            row["aliases"] = []
        index[row["slug"]] = row
    if not index:
        raise ValueError("no catalog entries")
    return index


def registry(refresh, provider="thesvg"):
    if provider == "cn":
        return china.INDEX, "bundled index / live SVG"
    cache = CACHE if provider == "thesvg" else CACHE.with_name(provider + "-v1.json")
    parse = lambda data: parse_index(data) if provider == "thesvg" else external_index(provider, data)
    cached = None
    try:
        if cache.stat().st_size <= 12_000_000:
            cached = parse(cache.read_bytes())
            if not refresh and 0 <= time.time() - cache.stat().st_mtime < 21600:
                return cached, "cache"
    except (ValueError, OSError, TypeError):
        pass
    for url in INDEXES[provider]:
        try:
            data = fetch(url, 12_000_000)
            index = parse(data)
        except (OSError, ValueError, TypeError, HTTPException):
            continue
        try:
            cache.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=cache.parent, delete=False) as handle:
                handle.write(data)
            os.replace(handle.name, cache)
        except OSError:
            pass
        return index, url
    if cached:
        return cached, "offline cache (possibly outdated)"
    raise ValueError("Registry unavailable. Check the network or retry later.")


def resolve(query, index, provider="thesvg"):
    term = key(query_name(query))
    if not term:
        return None, []
    lookup = UI_NAMES if provider == "lucide" else ALIASES
    direct = query.strip().lower()
    if direct in index:
        return index[direct], []
    if term in lookup:
        direct = lookup[term]
        if direct in index:
            return index[direct], []
        term = key(direct)
    if provider == "lucide":
        hits = [slug for slug in index if key(slug) == term]
        return (index[hits[0]], []) if len(hits) == 1 else (None, hits or [r["slug"] for r in search(query, index, provider, 8)])
    matches, suggestions = [], []
    for slug, row in index.items():
        names = [key(s) for s in [slug, row["title"], *row.get("aliases", [])] if isinstance(s, str)]
        if term in names:
            matches.append(slug)
        elif any(term in n for n in names):
            suggestions.append(slug)
    if len(matches) == 1:
        return index[matches[0]], []
    return None, (matches or sorted(suggestions, key=len))[:8]


def check_svg(raw):
    text = raw.decode("utf-8-sig")
    if re.search(r"<!DOCTYPE|<!ENTITY|<\?xml-stylesheet|\x00", text, re.I):
        raise ValueError("external or invalid XML declaration")
    root = ET.fromstring(text)
    if root.tag not in ("{http://www.w3.org/2000/svg}svg", "svg"):
        raise ValueError("expected SVG root")
    for element in root.iter():
        tag = element.tag.split("}")[-1].lower()
        if tag in {"script", "foreignobject", "iframe", "object", "embed", "a", "audio",
                   "video", "image", "feimage", "set", "animate", "animatecolor", "animatetransform", "animatemotion"}:
            raise ValueError("unsupported SVG element")
        for attr, value in element.attrib.items():
            name = attr.split("}")[-1].lower()
            if name.startswith("on") or name in {"base", "src"}:
                raise ValueError("unsupported SVG attribute")
            if name == "href" and not re.fullmatch(r"#[^\s]+", value):
                raise ValueError("external reference")
        css = " ".join(element.attrib.values())
        if tag == "style":
            css += (element.text or "")
        if (tag == "style" or "style" in element.attrib) and ("\\" in css or "/*" in css):
            raise ValueError("unsupported stylesheet")
        if re.search(r"@import|javascript\s*:", css, re.I):
            raise ValueError("unsupported reference")
        for ref in re.finditer(r"url\s*\(([^)]*)\)", css, re.I):
            if not ref[1].strip().strip("'\"").startswith("#"):
                raise ValueError("external paint reference")
    return raw


def save_unique(folder, stem, ext, data):
    folder.mkdir(parents=True, exist_ok=True)
    for n in range(1000):
        name = stem + (f"-{n+1}" if n else "") + ext
        path = folder / name
        try:
            with path.open("xb") as f:
                f.write(data)
            return path.resolve()
        except FileExistsError:
            if not path.is_symlink() and path.is_file() and path.stat().st_size == len(data) and path.read_bytes() == data:
                return path.resolve()
    raise ValueError("output directory has too many name conflicts")


def get_one(job):
    item, path = job
    provider = item.get("library", "thesvg")
    prefixes = china.urls(item["slug"], path) if provider == "cn" else ASSETS[provider]
    for prefix in prefixes:
        try:
            raw = check_svg(fetch(prefix + path, 2_000_000))
            if item.get("attribution") == "tdesign":
                raw = china.normalize(raw)
            item["source"] = prefix + path
            return raw
        except (OSError, ValueError, ET.ParseError, HTTPException, LookupError) as ex:
            reason = str(ex)
    item["error"] = "No verified SVG returned. " + reason[:120]
    return None



INDEXES = {
    "thesvg": SOURCES,
    "simple": ("https://cdn.jsdelivr.net/npm/simple-icons@latest/data/simple-icons.json",
               "https://unpkg.com/simple-icons@latest/data/simple-icons.json"),
    "lucide": ("https://cdn.jsdelivr.net/npm/lucide-static@latest/tags.json",
               "https://cdn.jsdelivr.net/npm/lucide-static@latest/icon-nodes.json"),
    "cn": (),
}
ASSETS = {
    "thesvg": [CDN + "/public", SITE, RAW + "/public"],
    "simple": ["https://cdn.jsdelivr.net/npm/simple-icons@latest",
               "https://raw.githubusercontent.com/simple-icons/simple-icons/develop"],
    "lucide": ["https://cdn.jsdelivr.net/npm/lucide-static@latest",
               "https://raw.githubusercontent.com/lucide-icons/lucide/main"],
}
UI_NAMES = {
    "搜索": "search", "放大镜": "search", "相机": "camera", "照相机": "camera",
    "设置": "settings", "齿轮": "settings", "主页": "house", "首页": "house", "home": "house",
    "关闭": "x", "勾选": "check", "对勾": "check", "下载": "download", "上传": "upload",
    "用户": "user", "分享": "share-2", "收藏": "star", "星星": "star", "爱心": "heart",
    "购物车": "shopping-cart", "邮箱": "mail", "菜单": "menu", "复制": "copy", "编辑": "pencil",
    "删除": "trash-2", "添加": "plus", "加号": "plus", "图片": "image", "文件夹": "folder",
    "播放": "play", "暂停": "pause", "锁": "lock", "消息": "message-circle", "日历": "calendar",
    "箭头": "arrow-right", "返回": "arrow-left", "文件": "file", "二维码": "qr-code",
    "铃铛": "bell", "地球": "globe", "链接": "link", "刷新": "refresh-cw", "工具": "wrench",
}


def external_index(provider, data):
    rows = json.loads(data)
    index = {}
    if provider == "lucide" and isinstance(rows, dict):
        for slug, tags in rows.items():
            if SLUG.fullmatch(slug):
                index[slug] = dict(slug=slug, title=slug.replace("-", " ").title(),
                                   aliases=[x for x in tags if isinstance(x, str)] if isinstance(tags, list) else [],
                                   variants={"default": f"/icons/{slug}.svg"}, license="ISC / MIT",
                                   guidelines="https://lucide.dev/license")
    elif provider == "simple" and isinstance(rows, list):
        for row in rows:
            if not isinstance(row, dict):
                continue
            slug = row.get("slug")
            if not isinstance(slug, str) or not SLUG.fullmatch(slug) or not isinstance(row.get("title"), str):
                continue
            names = row.get("aliases") or {}
            license_info = row.get("license") or {}
            aliases = list((names.get("loc") or {}).values()) + list(names.get("aka") or []) if isinstance(names, dict) else []
            info = license_info.get("type") if isinstance(license_info, dict) else license_info
            index[slug] = dict(slug=slug, title=row["title"], aliases=aliases,
                               variants={"default": f"/icons/{slug}.svg"}, license=info or "See brand terms",
                               guidelines=row.get("guidelines") or row.get("source"))
    if not index:
        raise ValueError("Empty or invalid " + provider + " index")
    return index


def describe(row, provider):
    slug = row["slug"]
    if provider == "cn":
        return dict(library=provider, **{k: row[k] for k in ("title", "slug", "page", "license",
                    "guidelines", "attribution") if k in row}, variants=list(row["variants"]))
    pages = {"lucide": "https://lucide.dev/icons/" + slug,
             "simple": "https://simpleicons.org/?q=" + slug,
             "thesvg": SITE + "/icon/" + slug}
    return dict(library=provider, title=row["title"], slug=slug, variants=list(row["variants"]),
                license=row.get("license"), guidelines=row.get("guidelines"), page=pages[provider])


def search(query, index, provider, limit):
    query = query_name(query)
    norm = key(query)
    aliases = UI_NAMES if provider == "lucide" else ALIASES
    terms = {norm, key(aliases.get(norm, query))} - {""}
    scores = []
    for slug, row in index.items():
        main = [key(slug), key(row["title"])]
        alternates = [key(s) for s in row.get("aliases", []) if isinstance(s, str)]
        score = 6
        for t in terms:
            if t in main:
                score = 0
            elif t in alternates:
                score = min(score, 1)
            elif any(n.startswith(t) for n in main):
                score = min(score, 2)
            elif any(t in n for n in main):
                score = min(score, 3)
            elif any(t in n for n in alternates):
                score = min(score, 4)
        if score < 6:
            scores.append((score, len(slug), slug))
    return [describe(index[slug], provider) for _, _, slug in sorted(scores)[:limit]]

def arguments():
    cli = argparse.ArgumentParser(description="Find, export and arrange SVG icons.")
    cli.add_argument("names", nargs="*", help="Names, optionally prefixed with cn:, thesvg:, simple: or lucide:")
    cli.add_argument("--library", choices=[*INDEXES, "all"])
    cli.add_argument("--input", action="append", type=Path, default=[], help="Local file or directory. Repeatable.")
    cli.add_argument("--recursive", action="store_true", help="Also read source subdirectories")
    cli.add_argument("--variant", help="Exact catalog variant, overrides automatic selection")
    cli.add_argument("--limit", type=int, default=5, choices=range(1, 21), metavar="1..20")
    cli.add_argument("--out", type=Path, default=Path("svg-icons"))
    cli.add_argument("--refresh", action="store_true")
    cli.add_argument("--size", type=artwork.dimensions, help="SVG and PNG canvas, e.g. 128 or 512x256")
    cli.add_argument("--png", action="store_true", help="Transparent PNG (default 512x512)")
    cli.add_argument("--ico", action="store_true", help="Multi-resolution favicon")
    cli.add_argument("--react", action="store_true", help="React JSX component for each icon")
    cli.add_argument("--compress", action="store_true", help="Lossless SVG whitespace cleanup")
    cli.add_argument("--preview", action="store_true", help="Standalone visual selector")
    cli.add_argument("--wall", action="store_true", help="Generate SVG wall. With --png also render wall PNG")
    cli.add_argument("--columns", type=int, default=0, help="Number of columns, default auto")
    cli.add_argument("--cell", type=artwork.dimensions, default=(248, 156))
    cli.add_argument("--gap", type=int, default=24)
    cli.add_argument("--background", help="Wall background and target color: transparent or #RRGGBB")
    cli.add_argument("--theme", choices=["auto", "light", "dark", "original"], default="auto",
                     help="Adapt icons to the target, or use original to disable adaptation")
    cli.add_argument("--zip", action="store_true")
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="List exact matches and versions")
    mode.add_argument("--search", action="store_true", help="Search all libraries unless --library is specified")
    mode.add_argument("--links", action="store_true", help="Check links without saving icons")
    args = cli.parse_args()
    if not args.names and not args.input:
        cli.error("Give names or --input")
    if (args.list or args.links or args.search) and any([args.input, args.zip, args.size,
                                                        args.png, args.react, args.ico, args.wall, args.compress]):
        cli.error("Select names after searching. Run export separately.")
    if args.preview and (args.links or args.list):
        cli.error("Use --search --preview for a visual comparison.")
    if args.columns < 0 or args.gap < 0:
        cli.error("Negative columns and gaps are invalid")
    if args.search and args.library is None:
        args.library = "all"
    if args.background is None:
        args.background = contrast.SURFACES.get(args.theme, "transparent") if args.wall else "transparent"
    if not re.fullmatch(r"transparent|#[0-9a-fA-F]{6}", args.background):
        cli.error("Use transparent or a six-digit hex color for --background")
    args.target = contrast.target(args.theme, args.background, args.wall)
    return args


def download(job):
    item, path, fallback = job
    raw = get_one((item, path))
    if raw is None and fallback:
        item["warning"] = "Theme version unavailable. Using default."
        item.pop("error")
        item["variant"] = "default"
        raw = get_one((item, fallback))
    return raw


def default_library(name):
    # Keep the original source for existing brands and avoid loading remote indexes for CN-only requests.
    row, _ = resolve(name, china.INDEX, "cn")
    if not row or row["slug"] in {"qq", "alipay", "qwen"} or key(name) == "spark":
        return "thesvg"
    return "cn"


def collect(args, result):
    tasks, jobs, sources = [], [], {}
    for name in args.names:
        prefix, sep, query = name.partition(":")
        if sep and prefix in INDEXES:
            tasks.append((prefix, query))
        else:
            providers = INDEXES if args.library == "all" else [args.library or default_library(name)]
            tasks.extend((p, name) for p in providers)
    def load(provider):
        try:
            return registry(args.refresh) if provider == "thesvg" else registry(args.refresh, provider)
        except (OSError, ValueError, TypeError) as exc:
            return {}, str(exc)
    providers = list(dict.fromkeys(p for p, q in tasks))
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        sources = dict(zip(providers, pool.map(load, providers)))
    result["catalog"] = {p: info for p, (_, info) in sources.items()}
    if providers == ["thesvg"]:
        result["catalog"] = sources["thesvg"][1]
    seen = set()
    for provider, query in tasks:
        item = dict(query=query, library=provider)
        result["results"].append(item)
        index, info = sources[provider]
        if not index:
            item["error"] = info
            continue
        if args.search:
            item["matches"] = search(query, index, provider, args.limit)
            continue
        row, candidates = resolve(query, index, provider)
        if row is None:
            item.update(error="No exact match. Check suggestions.", candidates=candidates)
            continue
        item.update(describe(row, provider))
        names = UI_NAMES if provider == "lucide" else ALIASES
        item["keywords"] = [name for name, match in names.items() if key(match) == key(row["slug"])]
        if provider == "cn":
            item["keywords"].extend(row["aliases"])
        if args.list:
            continue
        variants = row["variants"]
        preferred = contrast.theme(args.target) if args.target else None
        requested = args.variant or (preferred if preferred in variants else "default")
        variant = next((k for k in variants if key(k) == key(requested) and VARIANT.fullmatch(k)), None)
        if variant is None:
            item["error"] = "Requested variant unavailable"
            continue
        path = variants[variant]
        fallback = None
        if provider == "thesvg":
            valid = isinstance(path, str) and PATH.fullmatch(path)
            if args.variant is None and variant != "default":
                original = variants["default"]
                if isinstance(original, str) and PATH.fullmatch(original) and original != path:
                    fallback = original
        elif provider == "cn":
            valid = path in china.INDEX[row["slug"]]["variants"].values()
        else:
            valid = path == "/icons/" + row["slug"] + ".svg"
        if not valid:
            item["error"] = "Invalid asset path"
            continue
        item["variant"] = variant
        ident = (provider, row["slug"], variant)
        if ident in seen:
            item["duplicate"] = True
            continue
        seen.add(ident)
        jobs.append((item, path, fallback))
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for (item, _, _), raw in zip(jobs, pool.map(download, jobs)):
            if raw and not args.links:
                stem = ("" if item["library"] == "thesvg" else item["library"] + "-") + item["slug"] + "-" + item["variant"]
                yield item, stem, raw


def local_files(args, result):
    seen = set()
    out = args.out.resolve()
    ignore = {".git", ".runtime", "node_modules", ".venv", "__pycache__"}
    for src in args.input:
        if not src.exists():
            result["results"].append(dict(query=str(src), error="Input does not exist"))
            continue
        if src.is_dir():
            if out == src.resolve():
                raise ValueError("Choose an output folder separate from the input directory")
            paths = []
            for root, dirs, files in os.walk(src):
                dirs[:] = sorted(d for d in dirs if args.recursive and d not in ignore and
                                 (Path(root) / d).resolve() != out and not (Path(root) / d).is_symlink())
                paths.extend(Path(root) / f for f in sorted(files) if f.lower().endswith(".svg"))
        else:
            paths = [src]
        if not paths:
            result["results"].append(dict(query=str(src), error="No SVG files in input folder"))
        for path in paths:
            if path.resolve() in seen:
                continue
            seen.add(path.resolve())
            item = dict(query=str(path), library="local", title=path.stem, slug=path.stem,
                        variant="original", source=path.name, license="Check input file rights")
            result["results"].append(item)
            try:
                if path.suffix.lower() != ".svg" or not path.is_file() or path.is_symlink():
                    raise ValueError("Expected a regular SVG file")
                if path.stat().st_size > 5_000_000:
                    raise ValueError("Local SVG exceeds 5 MB")
                raw = check_svg(path.read_bytes())
            except (OSError, ValueError, ET.ParseError, LookupError) as exc:
                item["error"] = str(exc)
                continue
            stem = re.sub(r"[^\w.-]+", "-", path.stem)[:100].strip(".-") or "icon"
            yield item, stem, raw


def main():
    args = arguments()
    result = {"results": []}
    loaded = list(collect(args, result)) if args.names else []
    if args.search and args.preview:
        candidates = list(dict.fromkeys(m["library"] + ":" + m["slug"]
                               for r in result["results"] for m in r.get("matches", [])))
        if candidates:
            result["search"] = result["results"]
            result["results"] = [r for r in result["search"] if "error" in r]
            args.search = args.refresh = False
            args.names = candidates
            loaded = list(collect(args, result))
        else:
            result["errors"] = {"preview": "No matching icons to preview"}
    loaded.extend(local_files(args, result))
    if loaded:
        deliver.export(args, result, loaded, save_unique)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result.get("errors") or any("error" in x or x.get("errors") for x in result["results"]) else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (OSError, ValueError, RecursionError, ET.ParseError) as err:
        print(json.dumps({"error": str(err)}, ensure_ascii=False))
        sys.exit(2)

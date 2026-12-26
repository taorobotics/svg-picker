"""Rebuild the public, paginated gallery from pinned npm snapshots. No package code is executed."""
import base64
import hashlib
import io
import json
import re
import sys
import tarfile
import urllib.request
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/svg-picker/scripts"
sys.path.insert(0, str(SCRIPTS))
import contrast
import domestic
import pick

DOCS = ROOT / 'docs'
OUT = DOCS / 'catalog'
# npm tarball checksums, in the same order as the sources below
THE = "@thesvg/icons@4.1.10"
LOBE = "@lobehub/icons-static-svg@1.107.0"
LUCIDE = "lucide-static@1.96.0"
INTEGRITY = {
    THE: "iOEK2d8lG4tEA3LsK88NCwfPCvaGwCJ9Ca+Z7t+iijZ/ZzWFi9I5z0UqBsxU590wad/fOFmFon06vW/7Ep/07A==",
    LOBE: "eCcev8PGmtOMm67S/bzLHM/XH9XOMbdv5PW8h2gfpT7O81DbD+dz+91+I5P9YPS1HdLXViXFsHZH/jUBBvJNcA==",
    LUCIDE: "xjj8LLed8VFbH0iG45D7SCUkA/kZbGWP0vCwsufIeZE2TaGMJ4b8yKMY6dguauvTaNpliK1ofjAfiIuHY0USzQ==",
}


def archive(package):
    name, version = package.rsplit('@', 1)
    file = name.split('/')[-1] + '-' + version + '.tgz'
    if len(sys.argv) == 2:
        data = (Path(sys.argv[1]) / file).read_bytes()
    else:
        with urllib.request.urlopen(f'https://registry.npmjs.org/{name}/-/{file}', timeout=120) as response:
            data = response.read()
    if hashlib.sha512(data).digest() != base64.b64decode(INTEGRITY[package]):
        raise ValueError(f"Unexpected checksum for {file}")
    return tarfile.open(fileobj=io.BytesIO(data), mode='r:gz')


def key(text):
    return re.sub(r'[\s._-]+', '', text).casefold()


def read_aliases():
    aliases = {}
    for name, slug in json.loads((SCRIPTS / "aliases.json").read_text('utf8')).items():
        aliases.setdefault(slug, []).append(name)
    for line in (Path(__file__).with_name('search.txt')).read_text('utf8').splitlines():
        if line and not line.startswith('#'):
            slug, *words = line.split()
            aliases.setdefault(slug, []).extend(words)
    return aliases


def brands():
    with archive(THE) as package:
        for member in package:
            if not re.fullmatch('package/dist/[a-z0-9-]+[.]js', member.name):
                continue
            source = package.extractfile(member).read().decode()
            fields = dict(re.findall(r'^export const (slug|title|aliases|categories|license) = (.*);$', source, re.M))
            if fields.get("license") != '"CC0-1.0"':
                continue
            meta = {k: json.loads(v) for k, v in fields.items()}
            slug = meta['slug']
            # Simple Icons lists different terms for NixOS. Never guess at JS interpolation.
            if slug == "nixos":
                continue
            match = re.search(r'^  "default": `([^`]+)`', source, re.M)
            if not match or '\\' in match[1] or '${' in match[1]:
                continue
            yield ('thesvg', slug, meta["title"], meta["aliases"] + meta["categories"],
                   match[1].encode(), f'{THE}/dist/{slug}.js', 'https://thesvg.org/icon/' + slug)

    with archive(LOBE) as package:
        files = set(package.getnames())
        for path in sorted(files):
            if not re.fullmatch(r'package/icons/[a-z0-9]+[.]svg', path):
                continue
            slug = Path(path).stem
            color = path.replace('.svg', '-color.svg')
            file = color if color in files else path
            raw = package.extractfile(file).read()
            title = ET.fromstring(raw).findtext('{http://www.w3.org/2000/svg}title') or slug.capitalize()
            yield ('lobe', slug, title, ['AI'], raw, LOBE + file[7:], 'https://lobehub.com/icons/' + slug)


def interface():
    with archive(LUCIDE) as package:
        # tags.json lists canonical names only, so old aliases don't inflate the count.
        tags = json.load(package.extractfile('package/tags.json'))
        for slug in sorted(tags):
            path = 'icons/' + slug + '.svg'
            raw = package.extractfile('package/' + path).read()
            yield ('lucide', slug, slug.replace('-', ' ').title(), tags[slug], raw,
                   LUCIDE + '/' + path, 'https://lucide.dev/icons/' + slug)


def write_json(path, rows):
    path.write_bytes((json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + '\n').encode())


def chunks(rows, size):
    """Store only search fields up front. SVG payloads load on first use."""
    for n in range(0, len(rows), size):
        chunk = rows[n:n+size]
        payload = [r[-1] for r in chunk]
        filename = 'icons-' + hashlib.sha256(json.dumps(payload).encode()).hexdigest()[:12] + '.json'
        write_json(OUT / filename, payload)
        yield [filename, [list(r[:-1]) for r in chunk]]


def main():
    html = (DOCS / 'index.html').read_text('utf8')
    initial = json.loads(html.split('const {icons,credits,background,auto}=')[1].split(';\n')[0])['icons']
    names = {key(s) for row in initial if row['library'] != 'lucide' for s in (row['slug'], row['title'])}
    aliases = read_aliases()
    taken = {hashlib.sha256(base64.b64decode(row['uri'].split(',')[1])).digest() for row in initial}
    featured = """
    bilibili baidu taobao huawei xiaomi zhihu sina-weibo kuaishou meituan netease-cloud-music
    tencent alibaba kimi kling coze openclaw midjourney codex claudecode grok cursor anthropic
    perplexity hugging-face ollama openrouter n8n dify suno windsurf githubcopilot mistral
    model-context-protocol geminicli x facebook telegram reddit linkedin pinterest paypal visa
    mastercard netflix amazon aws tesla nike samsung sony nvidia shopify gmail google-drive
    google-chrome google-maps firefox cloudflare docker kubernetes react python typescript
    nextdotjs tailwind-css
    """.split()
    # Prefer a full brand mark over a badge, then retain the first spelling.
    rows = sorted(brands(), key=lambda r: (r[1].endswith('-badge'), r[0] != 'thesvg', r[2].lower()))
    icons = []
    for lib, slug, title, tags, raw, source, page in rows + list(interface()):
        if not re.fullmatch('[a-z0-9-]+', slug):
            raise ValueError(slug)
        base = slug.removesuffix('-badge')
        keys = {key(base), key(title.removesuffix(' (badge)'))}
        if lib == 'lucide':
            if slug == 'camera':
                continue
        elif keys & names:
            continue
        digest = hashlib.sha256(raw).digest()
        if digest in taken:
            continue
        try:
            pick.check_svg(raw)
            box = ET.fromstring(raw).get('viewBox')
            if box:
                dims = list(map(float, re.split(r'[,\s]+', box.strip())))
                if len(dims) != 4 or min(dims[2:]) <= 0:
                    raise ValueError("empty viewBox")
        except (ValueError, ET.ParseError) as error:
            print('Skipped', slug, error)
            continue
        taken.add(digest)
        if lib != 'lucide':
            names.update(keys)
        words = list(dict.fromkeys(aliases.get(base, []) + tags))
        if lib == 'lucide':
            words = aliases.get('ui/' + slug, [])
        fills = contrast.sample(raw)
        plate = [contrast.backing(fills, bg) for bg in ('#ffffff', '#111827')]
        icons.append((lib, slug, title, words, plate, source, page, raw.decode()))
    def order(row):
        lib, slug, title = row[:3]
        base = slug.removesuffix('-badge')
        if lib == 'lucide':
            return (2, slug)
        if base in featured:
            return (0, featured.index(base))
        return (1, title.casefold())
    icons.sort(key=order)
    OUT.mkdir(exist_ok=True)
    # Keep new collections in their own chunks so existing content hashes stay stable.
    catalog, credits = domestic.collect(Path(sys.argv[1]) if len(sys.argv) == 2 else None)
    for row in catalog:
        digest = hashlib.sha256(row[-1].encode()).digest()
        if digest in taken:
            raise ValueError(f"Duplicate artwork: {row[1]}")
        taken.add(digest)
    manifest = [*chunks(icons, 144), *chunks(catalog, 48)]
    write_json(OUT / 'index.json', manifest)
    write_json(OUT / 'notices.json', credits)
    print('Extra icons:', Counter(r[0] for r in icons))
    print('New Chinese collections:', Counter(r[0] for r in catalog))
    print('With featured icons:', len(initial) + len(icons) + len(catalog))


if __name__ == '__main__':
    main()

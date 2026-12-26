"""Curated Chinese product marks. Verify each upstream file before parsing it."""
import concurrent.futures
import hashlib
import io
import json
import re
import tarfile
import urllib.request
from pathlib import Path
from xml.etree import ElementTree as ET

import contrast
import pick

HERE = Path(__file__).parent
SVGLOGO = "HeyHuazi/SVGLOGO/824b482f898d07d83752547273b32b65532c694e"
PAY = "orzFly/payment-webfont-cn/f699522215d4a22d58e728a663a2f8705588e1d1"
NV = "nullice/NViconsLib_Silhouette/bda7a86faad52bc09ac640b5bd8be3cb31b35193"
ARC = "https://registry.npmjs.org/@iconify-json/arcticons/-/arcticons-1.2.64.tgz"
HASHES = {
    'svglogo.tgz': '213a77136eaf3ffc2b53999a894a09dda127e458a49aef23e3e2be8fcc42adff',
    'pay.tgz': 'aee1d77ab0bfeb703ef0a658a138ba80e3e3c1520291bf2ce5b392bb308d1282',
    'arc.tgz': '3e72825f3cc56aa770909a6c6bb841bb44db231938e4ab2e220f0c78d20c36bc',
}


def github(repo, file):
    project, rev = repo.rsplit('/', 1)
    return (f'https://raw.githubusercontent.com/{repo}/{file}',
            f'https://github.com/{project}/blob/{rev}/{file}')


def fetch(job):
    filename, url, checksum, folder = job
    if folder:
        data = (folder / filename).read_bytes()
    else:
        with urllib.request.urlopen(url, timeout=120) as resp:
            data = resp.read()
    if hashlib.sha256(data).hexdigest() != checksum:
        raise ValueError(f'Unexpected checksum for {filename}')
    return filename, data


def resources(entries, folder):
    jobs = []
    for name, ref in [('svglogo.tgz', SVGLOGO), ('pay.tgz', PAY), ('arc.tgz', ARC)]:
        project, rev = ref.rsplit('/', 1)
        url = ARC if ref == ARC else f'https://codeload.github.com/{project}/tar.gz/{rev}'
        jobs.append((name, url, HASHES[name], folder))
    for lib, key, _, sha, *_ in entries:
        if lib == 'nv':
            jobs.append((f'nv-{key}.svg', github(NV, f'svg/CN_{key}.svg')[0], sha, folder))
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        data = dict(pool.map(fetch, jobs))
    for name in HASHES:
        with tarfile.open(fileobj=io.BytesIO(data.pop(name)), mode="r:gz") as tf:
            for item in tf:
                if not item.isfile():
                    continue
                path = item.name.split('/', 1)[-1]
                if path.startswith('static/library/') and path.endswith('.svg'):
                    data[path] = tf.extractfile(item).read()
                elif path in ('svg/tenpay.svg', 'svg/unionpay.svg', 'icons.json', 'LICENSE', 'DISCLAIMER'):
                    data[(name, path)] = tf.extractfile(item).read()
    return data


def scalable(raw):
    # Some source marks have only fixed dimensions. Preserve the artwork and viewport.
    pick.check_svg(raw)
    attrs = ET.fromstring(raw).attrib
    if 'viewBox' not in attrs:
        width, height = (attrs[k].removesuffix('px') for k in ('width', 'height'))
        if not all(re.fullmatch(r'\d+(?:\.\d+)?', n) and float(n) > 0 for n in (width, height)):
            raise ValueError("Invalid SVG dimensions")
        box = f'<svg viewBox="0 0 {width} {height}"'.encode()
        raw = raw.replace(b'<svg', box, 1)
    return pick.check_svg(raw)


def collect(folder=None):
    lines = (HERE / 'domestic.txt').read_text('utf8').splitlines()
    entries = [line.split() for line in lines if line and not line.startswith('#')]
    data = resources(entries, folder)
    arc = json.loads(data['arc.tgz', 'icons.json'])
    icons = []
    for lib, key, title, _, *tags in entries:
        if lib == 'arc':
            mark = arc['icons'][key]
            w, h = (mark.get(k, arc[k]) for k in ('width', 'height'))
            raw = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{mark["body"]}</svg>'.encode()
            source = 'https://cdn.jsdelivr.net/npm/@iconify-json/arcticons@1.2.64/icons.json#' + key
            page = 'https://icon-sets.iconify.design/arcticons/' + key + '/'
        elif lib == 'nv':
            raw = data[f'nv-{key}.svg']
            source, page = github(NV, f'svg/CN_{key}.svg')
        elif lib == 'pay':
            file = 'svg/' + key + '.svg'
            raw = data['pay.tgz', file]
            raw = raw.replace(b'<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">', b'')
            source, page = github(PAY, file)
        elif lib == 'svg':
            file = 'static/library/' + key + '.svg'
            raw = data[file]
            source, page = github(SVGLOGO, file)
        else:
            raise ValueError(lib)
        raw = scalable(raw)
        slug = re.sub('[^a-z0-9]+', '-', key.split('/')[-1].lower()).strip('-')
        fills = contrast.sample(raw)
        plates = [contrast.backing(fills, bg) for bg in ('#ffffff', '#111827')]
        icons.append((lib, slug, title, tags, plates, source, page, raw.decode()))
    credits = {
        'svg': 'SVGLOGO · https://github.com/HeyHuazi/SVGLOGO\n'
               '仅供学习与参考。标志图形和商标归各自权利人所有，使用前请核对品牌授权。部分文件补充了 viewBox。\n'
               'The following MIT notice covers the project, not individual trademarks.\n'
               + data['svglogo.tgz', 'LICENSE'].decode().strip(),
        'arc': 'Arcticons by Donnnno and contributors · https://github.com/Arcticons-Team/Arcticons\n'
               'CC BY-SA 4.0 · https://creativecommons.org/licenses/by-sa/4.0/\n'
               'Iconify @iconify-json/arcticons 1.2.64. Paths packaged as standalone SVG, with original line art preserved.',
        'nv': 'NViconsLib Silhouette by nullice · https://github.com/nullice/NViconsLib_Silhouette\n'
              'CC BY 4.0 · https://creativecommons.org/licenses/by/4.0/ · Original silhouettes.\n'
              '商标归各自权利人所有。商业使用请向相应权利人确认授权。',
        'pay': 'Payment Webfont China · https://github.com/orzFly/payment-webfont-cn\n'
               'CC0 1.0 · https://creativecommons.org/publicdomain/zero/1.0/\n'
               'External DTD removed or viewBox added for standalone use.\n'
               + data['pay.tgz', 'DISCLAIMER'].decode().strip()
    }
    return icons, credits

"""Rebuild the self-hosted variable WOFF2 subsets with python -m pip install "fonttools[woff]".

Run python tools/build_fonts.py FONT_DIR using these Google Fonts snapshots:
  google/fonts@a85815a42757630ce188fdad368c2dfc444d4773/ofl/notosanssc
  google/fonts@b31870aff700ab7a1d74fa0c6887d95beb9e0037/ofl/manrope
Save each Family[wght].ttf as Family.ttf and OFL.txt as OFL-Family.txt
in FONT_DIR, using the family names NotoSansSC and Manrope.
"""
import argparse
import hashlib
import re
from html import unescape
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

DOCS = Path(__file__).resolve().parents[1] / "docs"
OUT = DOCS / "fonts"
EXTRA = (
    "，。！？；：（）【】《》「」『』、‘’“”·—…￥＋／％×÷±←↑→↓↗✓★☆"
    "首页搜索查找筛选全部品牌图标库分类界面国内海外常用热门推荐最新精选"
    "清空选择取消确定返回上一页下一页预览详情复制代码下载打包来源使用说明"
    "深色浅色系统主题背景颜色切换透明网格尺寸大小列表显示隐藏展开收起关闭"
    "收藏夹最近浏览历史记录暂无结果重新加载网络请求失败成功请稍后再试"
    "登录注册分享保存文件格式导入导出版权许可协议项目赞助商作者自营"
)


def page_text():
    parts = [EXTRA]
    for path in [DOCS / "index.html", DOCS / "picker.js", DOCS / "catalog/index.json"]:
        if path.name == "picker.js" and not path.exists():
            continue
        text = unescape(path.read_text(encoding="utf-8"))
        # Embedded gallery records can use JSON-escaped Chinese names.
        parts.append(re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), text))
    return set(map(ord, "".join(parts)))


def build(folder, family, stem, checksum, characters):
    source = folder / (family + ".ttf")
    if hashlib.sha256(source.read_bytes()).hexdigest() != checksum:
        raise ValueError(f"Unexpected {family} source. Check the Google Fonts revision.")
    notice = f"OFL-{family}.txt"
    lines = (folder / notice).read_text(encoding="utf-8").splitlines()
    options = subset.Options()
    options.name_IDs += [13, 14, 16, 17]  # License and typographic names.
    options.layout_features += ["tnum", "pnum"]
    options.hinting = False
    with TTFont(source, recalcTimestamp=False) as font:
        wanted = characters.intersection(font.getBestCmap())
        task = subset.Subsetter(options=options)
        task.populate(unicodes=wanted)
        task.subset(font)
        font.flavor = "woff2"
        output = OUT / (stem + ".woff2")
        font.save(output)
    with TTFont(output) as check:
        axis = next(a for a in check["fvar"].axes if a.axisTag == "wght")
        if not (axis.minValue <= 400 and axis.maxValue >= 800 and wanted <= check.getBestCmap().keys()):
            raise ValueError(f"Incomplete subset: {output}")
        print(f"{stem}: {len(wanted)} codepoints, {output.stat().st_size:,} bytes, "
              f"wght {axis.minValue:g}–{axis.maxValue:g}")
    (OUT / notice).write_bytes(("\n".join(line.rstrip() for line in lines).rstrip() + "\n").encode())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("font_dir", type=Path)
    folder = parser.parse_args().font_dir
    OUT.mkdir(exist_ok=True)
    latin = set(range(0x20, 0x250)) | set(range(0x300, 0x370)) | set(range(0x2000, 0x20D0))
    build(folder, "Manrope", "manrope",
          "3ae11c49db0455a3cc33e37d380f20fdb8c7f8b41dc07625c177e3d87a9d6ae6", latin)
    build(folder, "NotoSansSC", "noto-sans-sc",
          "a3041811a78c361b1de50f953c805e0244951c21c5bd412f7232ef0d899af0da",
          page_text() | set(range(0x20, 0x7F)))

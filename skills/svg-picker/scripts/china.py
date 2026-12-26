"""Small local catalog of explicitly named Chinese brand assets, without SVG payloads."""
from xml.etree import ElementTree as ET

TDS = "tdesign-icons-svg@0.4.8"
TD_URLS = ("https://cdn.jsdelivr.net/npm/" + TDS, "https://unpkg.com/" + TDS)
LOBE = "@lobehub/icons-static-svg@1.107.0"
LOBE_URLS = ("https://cdn.jsdelivr.net/npm/" + LOBE, "https://unpkg.com/" + LOBE)
DY_URLS = tuple("https://lf%d-static.bytednsdoc.com/obj/eden-cn/ulkphgeh7nuvspognuhbo"
                "/douyin_web/img/images" % n for n in (3, 6, 9))

# The public key is independent of the upstream filename.
BRANDS = {
    "wechatpay": ("微信支付", "wechatpay", ["WeChat Pay", "Weixin Pay", "微信付款", "微信支付标志"]),
    "wechat-miniprogram": ("微信小程序", "miniprogram", ["WeChat Mini Program", "Weixin Mini Program",
                                                       "小程序", "微信小程序标志", "WeApp", "miniprogram"]),
    "wecom": ("企业微信", "wecom", ["WeCom", "WeChat Work", "企微", "微信企业版"]),
    "tencent-meeting": ("腾讯会议", "tencentmeeting", ["Tencent Meeting"]),
    "wechat-workdocs": ("企业微信文档", "wechat-workdocs", ["WeChat WorkDocs", "企微文档"]),
    "qq": ("腾讯 QQ", "qq", ["QQ", "腾讯QQ"]),
    "alipay": ("支付宝", "alipay", ["Alipay"]),
    "tapd": ("TAPD", "tapd", ["腾讯TAPD"]),
    "tdesign": ("TDesign", "tdesign", ["腾讯设计体系", "腾讯TDesign"]),
    "iwiki": ("iWiki", "iwiki", ["腾讯iWiki"]),
    "hiflow": ("腾讯轻联", "hiflow", ["HiFlow"]),
}

AI = {
    "jimeng": ("即梦", ["Jimeng", "即梦AI"]),
    "hunyuan": ("腾讯混元", ["Hunyuan", "混元"]),
    "qwen": ("通义千问", ["Qwen", "千问"]),
    "yuanbao": ("腾讯元宝", ["Yuanbao", "元宝"]),
    "wenxin": ("百度文心", ["Wenxin", "文心一言", "文心"]),
    "bailian": ("阿里云百炼", ["BaiLian", "阿里百炼", "百炼"]),
    "spark": ("讯飞星火", ["iFlytek Spark", "星火大模型"]),
    "stepfun": ("阶跃星辰", ["StepFun"]),
    "modelscope": ("魔搭社区", ["ModelScope", "魔搭"]),
    "siliconcloud": ("硅基流动 SiliconCloud", ["SiliconCloud", "硅基流动"]),
    "qingyan": ("智谱清言", ["Qingyan", "清言"]),
    "codebuddy": ("腾讯 CodeBuddy", ["CodeBuddy", "腾讯云代码助手"]),
    "trae": ("TRAE", ["Trae AI"]),
    "vidu": ("Vidu", ["生数 Vidu"]),
    "longcat": ("美团 LongCat", ["LongCat"]),
}


def catalog():
    index = {}
    for slug, (title, icon, aliases) in BRANDS.items():
        base = "/src/logo-" + icon
        index[slug] = dict(slug=slug, title=title, aliases=aliases, license="MIT (TDesign icons)",
                           page="https://www.npmjs.com/package/tdesign-icons-svg/v/0.4.8",
                           guidelines=TD_URLS[0] + "/LICENSE", attribution="tdesign",
                           variants={"default": base + "-filled.svg", "outline": base + ".svg"})
    for slug, (title, aliases) in AI.items():
        color = "/icons/" + slug + "-color.svg"
        index[slug] = dict(slug=slug, title=title, aliases=aliases, license="MIT (Lobe Icons)",
                           page="https://lobehub.com/icons/" + slug,
                           guidelines="https://github.com/lobehub/lobe-icons/blob/master/LICENSE",
                           attribution="lobe", variants={"default": color, "color": color,
                                                        "mono": "/icons/" + slug + ".svg"})
    # Douyin's horizontal Chinese mark is a distinct asset, never a TikTok fallback.
    index["douyin"] = dict(slug="douyin", title="抖音", aliases=["Douyin", "抖音短视频", "抖音横版"],
                           page="https://www.douyin.com/", guidelines=None,
                           license="Douyin brand asset. Check brand terms before use.",
                           variants={"default": "/logo-horizontal.svg", "wordmark": "/logo-horizontal.svg"})
    return index


INDEX = catalog()


def urls(slug, path):
    if slug not in INDEX or path not in INDEX[slug]["variants"].values():
        raise ValueError("Unknown CN asset")
    if slug in AI:
        return LOBE_URLS
    return DY_URLS if slug == "douyin" else TD_URLS


def normalize(raw):
    # This package uses the JSX-like attribute view-box. Standalone SVG needs viewBox.
    root = ET.fromstring(raw)
    if "view-box" in root.attrib and "viewBox" not in root.attrib:
        raw = raw.replace(b" view-box=", b" viewBox=", 1)
    if not ET.fromstring(raw).get("viewBox"):
        raise ValueError("Missing viewBox on TDesign icon")
    return raw

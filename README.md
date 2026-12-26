# SVG Picker · SVG 图标工具箱

[打开在线图标库](https://taorobotics.github.io/svg-picker/) · [复制提示词](#提示词) · [安装到 Codex](#安装) · [命令行用法](#命令行用法) · [版本说明](https://github.com/taorobotics/svg-picker/releases) · [MIT](LICENSE)

**[直接搜索和下载 SVG 图标 ↗](https://taorobotics.github.io/svg-picker/)**　在线图库收录了 **6,711 个 SVG**，包括 4,499 个品牌与产品图标、2,212 个界面图标。无需安装或登录。部分品牌有不同版本，数量按图标文件统计。

**[浏览 364 个国内品牌图标 ↗](https://taorobotics.github.io/svg-picker/?category=cn)**　试试搜索“京东”“拼多多”“闲鱼”“飞书”“滴滴”“爱奇艺”或“工行”。标注“线框”或“剪影”的图标是社区绘制的版本。

想找更多标志、转换 PNG 或生成 Logo 墙，可以安装 Codex Skill，再用一句话取图。

```text
用 $svg-picker 找 OpenAI、Claude、Google、GitHub、微信和抖音的 Logo。保留每个品牌的 SVG，再生成一个预览网页，给我可以直接打开的链接。
```

[![SVG Picker 网页实拍，点击打开在线图标库](docs/preview.png)](https://taorobotics.github.io/svg-picker/)

### 只想用网页挑图？

打开[网页版](https://taorobotics.github.io/svg-picker/)，点一个热门搜索，或按 `/` 聚焦搜索框，试试“B站”“微信支付”“Cursor”或“可灵”。搜索覆盖整个图库，还可以按品牌、国内品牌、AI、界面或来源筛选。点名称看大图和出处，点图标即可多选。

- **查看已选**时，点“返回图库”可以回到之前的筛选条件、关键词和页码。
- **预览透明效果**时，切换浅色、深色或网格底。智能衬底只作用于预览，手动选择的底色会在切换界面主题时保留。
- **下载一张**得到 SVG，文件注释中附有适用的来源和许可说明。
- **下载多张**得到 ZIP，里面有 SVG、来源清单和适用的许可文件。每页最多 48 个图标。顶部的“下载本页”只下载当前页，底部的“下载所选”会保留跨页勾选。预览背景不会写到图标里。
- **离线使用**时，Skill 生成的 `preview.html` 包含该次选择的图标。直接双击仓库的 `docs/index.html` 只会显示 52 个内嵌样例。完整图库需要通过网页访问。

### 赞助商 · LinoRoute

以下两项服务均由 SVG Picker 作者运营。

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://shop.linoroute.com/"><img src="docs/linoroute-membership.svg" width="112" alt="LinoRoute 会员卡"><br><strong>AI 会员代充</strong></a>
      <p>开通或续费 ChatGPT、Claude、Gemini 会员，在官网或 App 使用。</p>
      <p>暂不支持在中国大陆购买或使用。</p>
      <a href="https://shop.linoroute.com/"><strong>查看会员套餐 ↗</strong></a>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://linoroute.com/"><img src="docs/linoroute-gateway.svg" width="112" alt="LinoRoute API 网关"><br><strong>AI API 中转站</strong></a>
      <p>用一个接口调用 GPT、Claude、Gemini 等模型，按实际用量付费。</p>
      <p>调用 API 无需订阅 AI 会员。</p>
      <a href="https://linoroute.com/"><strong>查看接入方式 ↗</strong></a>
    </td>
  </tr>
</table>

### 可以找哪些图标？

| 需求 | 例子 | 默认或可选来源 |
| --- | --- | --- |
| 海外品牌和 AI 产品 | OpenAI、Claude、Gemini、Google、Apple、Microsoft、Stripe、Instagram | [theSVG](https://github.com/glincker/thesvg) |
| 国内品牌、支付和 AI 产品 | 抖音、微信支付、微信小程序、企业微信、腾讯会议、即梦、腾讯混元 | 国内目录 `cn:`，也可在 theSVG 找微信、小红书等 |
| 单色品牌标志 | GitHub、Notion、Vercel、Figma | [Simple Icons](https://github.com/simple-icons/simple-icons) |
| 界面图标 | 搜索、设置、下载、相机 | [Lucide](https://lucide.dev/icons/) |
| 云服务 | AWS Lambda、Amazon S3 | theSVG |
| 自己的素材 | 项目里已有的静态 SVG | 本地处理，无需上传 |

海外品牌示例图由本项目生成，每行五个，最后一个 Vercel 使用 Simple Icons。Skill 的 `cn:` 内置目录有 27 项。网页版的「国内品牌」还会聚合多个图库，提供更多常用品牌和产品图标。

![15 个海外品牌，含 OpenAI、Claude、Gemini、GitHub、Figma、Google、Apple、Microsoft、Notion、Stripe、YouTube、Instagram、Spotify、Discord 和 Vercel](docs/global-logos.png)

## 提示词

安装后任选一段复制到 Codex。可以替换品牌名、尺寸、底色或文件路径。碰到相似名称时，加一句“找不到就列出缺失项，不要用别的品牌替代”。

### 01 · 写文章，找一组海外 Logo

```text
用 $svg-picker 找 OpenAI、Claude、Gemini、Google、Apple 和 Microsoft 的 SVG。按品牌分别保存到 article-logos，带上来源清单，最后给我一个 ZIP。
```

### 02 · 做支付页，区分国内外品牌

```text
用 $svg-picker 找微信支付、微信小程序、抖音、TikTok 和 Stripe。微信支付要带勾的支付图标，抖音要带中文的横版标志。每个保留 SVG，再导出 128×128 的 PNG，给我预览页。
```

### 03 · 对比多个图库，先选样式

```text
用 $svg-picker 同时搜索 GitHub 和 Notion，每个图库每个词最多取一个候选，放进同一个可以离线打开的预览网页。保留来源，我想先挑选再下载。
```

### 04 · 获取透明 PNG 和原始 SVG

```text
用 $svg-picker 给我微信的原始 SVG 和一张 512×512 的 PNG。保持比例和透明区域，直接给我两个文件链接。
```

### 05 · 给自己的网站做 favicon

```text
用 $svg-picker 把项目里的 public/logo.svg 做成一个包含 16、24、32、48、64、128、256 七档尺寸的 favicon.ico。另存到 exports/favicon，保留原图。
```

### 06 · 批量统一尺寸

```text
用 $svg-picker 处理 assets/logos 和子目录里的 SVG，统一到 128×128 的透明画布上，等比缩放并居中。每个导出 SVG 和 PNG，存到 exports/logos，不覆盖原文件。
```

### 07 · 压缩项目里的 SVG

```text
用 $svg-picker 递归压缩 assets/icons 里的 SVG，放进 exports/min。保留原文件，告诉我处理了多少个、总共省下多少字节，哪些文件没有处理成功。
```

### 08 · 生成 React 组件

```text
用 $svg-picker 从 Lucide 获取搜索、设置和下载图标，统一成 24×24，每个导出一个可传入 props 的 React JSX 组件。放到 exports/ui，再给我一个导入和使用的例子。
```

### 09 · 给产品主页做 Logo 墙

```text
用 $svg-picker 把 OpenAI、Claude、Gemini、GitHub、Figma、Google、Apple、Microsoft、Notion 和 Stripe 按这个顺序排成两行，每行五个。用白底，格子 180×100，间距 24 像素。给我整张 SVG 和 PNG，再附上单图。
```

### 10 · 同一组标志适配白天和夜间模式

```text
用 $svg-picker 为 GitHub、Apple、通义千问做两套 Logo 墙。背景分别是 #FFFFFF 和 #111827，每行三个，按背景自动选合适版本。两套分别保存到 light 和 dark，每套都给我预览页和 PNG。
```

### 11 · 找带文字的品牌标志

```text
用 $svg-picker 查 GitHub 有哪些版本，下载 theSVG 的 wordmark 字标和默认图形版，分开保存并告诉我文件名。没有指定版本时请列出可选项。
```

### 12 · 做一张云服务架构图的素材包

```text
用 $svg-picker 找 AWS Lambda 和 Amazon S3 的服务图标，再从 Lucide 找一个向右箭头。分别保留 SVG，打包并附上来源清单。不要用亚马逊购物网站的 Logo 代替云服务图标。
```

## 安装

如果你要在自己的 Codex 里按对话取新图或转换文件，可以把这句话发给 Codex。

```text
请从 https://github.com/taorobotics/svg-picker 的 skills/svg-picker 目录安装 SVG Picker，并为它安装 requirements.txt 中的可选依赖。
```

<details>
<summary>手动安装与运行环境</summary>

1. 下载 [svg-picker-skill.zip](https://github.com/taorobotics/svg-picker/releases/latest/download/svg-picker-skill.zip) 并解压。若从源码安装，取出 [skills/svg-picker](skills/svg-picker) 文件夹。
2. 将整个 `svg-picker` 文件夹放入 `~/.agents/skills/`，确认路径为 `~/.agents/skills/svg-picker/SKILL.md`。Windows 路径是 `%USERPROFILE%\.agents\skills\svg-picker\SKILL.md`。旧用户在原位置更新同名技能，保留自己的别名设置，避免安装两份。
3. 在 Codex 新对话中复制一段上面的提示词。如果暂未发现技能，重启客户端。其他安装位置见 [Codex 技能文档](https://developers.openai.com/codex/skills/)。

**环境**　查询、下载、改尺寸、压缩、生成 JSX、SVG 墙和离线预览需要 Python 3.9+。PNG、ICO 和 PNG 墙使用 Python 3.10+ 与 [resvg-py](https://pypi.org/project/resvg-py/0.6.0/)。无需图标 API Key、自建服务、Node.js 或浏览器扩展。

要启用全部功能，在安装后的 `svg-picker` 文件夹中运行一次下方命令。也可以让 Codex 代为执行。私有目录 `.runtime` 只供当前机器使用。

```sh
python -m pip install --only-binary=:all: --target .runtime -r requirements.txt
```

命令中的 `python` 可按环境换成 `python3` 或 `py -3`。

</details>

## 命令行用法

以下示例从源码仓库根目录运行。若在安装目录执行，脚本路径改为 `scripts/pick.py`。

| 任务 | 参数 | 结果 |
| --- | --- | --- |
| 同时搜索四个目录 | `--search --limit 3` | 按关键词和图库返回候选，单库可指定 `--library` |
| 导出 PNG | `--png --size 512` | 512×512 PNG，保留透明区域 |
| 网站 favicon | `--ico` | 16、24、32、48、64、128、256 七档 PNG 帧嵌入一个 ICO |
| 批量统一尺寸 | `--input logos --size 128` | 等比居中到 128×128 画布，横版图标两侧或上下留空 |
| 批量压缩 | `--input assets --recursive --compress` | 精简冗余空白、部分注释和路径分隔符，记录前后字节数 |
| 导出 React | `--react` | 单图一个 JSX 默认导出组件，传入 props，可复用渐变 ID |
| Logo 墙 | `--wall --columns 5 --png` | 一份独立 SVG、PNG 墙和每个图标的 PNG |
| 离线选择器 | `--preview` | 可搜索的 HTML，切换背景、复制 SVG 代码、勾选下载 SVG 包 |

### 先看图，再选来源

```sh
python skills/svg-picker/scripts/pick.py "微信" "相机" --search --limit 1 --preview
python skills/svg-picker/scripts/pick.py "GitHub" --list
python skills/svg-picker/scripts/pick.py "GitHub" --variant dark --links
```

`--search` 默认查四个目录，仅返回文字信息。加 `--preview` 会下载候选到本地，`--limit` 是每词每库的数量上限。预览页只含本次下载项。可在本地打开并离线筛选，浏览器限制剪贴板时会弹出可复制的代码。勾选导出的是 SVG 和对应来源，完整转换结果用脚本的 `--zip`。

指定 `cn:`、`thesvg:`、`simple:` 或 `lucide:` 前缀可以在同一批里混用不同图库。省略前缀时，内置国内品牌按名称匹配，其余品牌通常从 theSVG 获取。指定版本与来源不匹配时，工具返回可选项，不会擅自更换品牌。

### 国内品牌和背景适配

```sh
python skills/svg-picker/scripts/pick.py "抖音" "微信支付" "微信小程序" "企业微信" "通义千问" --wall --theme dark --preview --png --zip --out dark
python skills/svg-picker/scripts/pick.py "抖音" "即梦" "腾讯混元" "通义千问" --wall --background "#ffffff" --png --out light
python skills/svg-picker/scripts/pick.py "微信支付" "小程序" --library cn --variant outline
python skills/svg-picker/scripts/pick.py "cn:通义千问" "腾讯元宝" "魔搭" --preview
```

国内目录有 27 个条目，收录名称、版本和固定的来源路径。输入 `--library cn --search` 加关键词可以离线查这个目录，下载新图标需要联网。抖音提供带中文字的横版标志。微信支付、微信小程序等 11 项来自 TDesign，可选 `outline`。即梦、腾讯混元、通义千问等 15 项来自 Lobe Icons，可选 `mono`。通义千问的自动明暗版走 theSVG，想用彩色版请指定 `cn:通义千问`。详见[名称和版本清单](skills/svg-picker/scripts/china.py)。

| 用法 | 结果 |
| --- | --- |
| 默认 `--theme auto` | 根据实际底色选适配版本。透明墙按浅色页面判断。单独取图且没说背景时保留图库默认版。 |
| `--theme dark` 或 `--theme light` | 指定目标主题。墙默认用深蓝黑或白色，若需要透明墙可加 `--background transparent`。 |
| `--background "#182032"` | 使用指定的六位色值生成墙，按底色亮度选版本。只导出单图时也可指定使用环境。 |
| `--theme original` | 不自动切换版本、设置前景色或添加衬底。预览默认关闭智能衬底。 |

明确指定的 `--variant` 优先。当自动选择的版本下载失败，脚本会尝试同品牌的默认版本，并记录 `warning`。TDesign 和 Lucide 的可变色图标在暗底设为白色。对比度不足时，仅在墙和预览中增加衬底，单图不加底。清单中的 `display.backplate` 是建议的展示底色。预览页可以关闭“智能衬底”对比，透明网格始终显示真实透明边缘。切换预览背景不会改写下载文件。

安装依赖后，工具通过 resvg-py 和 Pillow 在本地采样可见像素。未安装时按简单填充色估算，复杂渐变、样式、半透明边缘仍需预览复核。

### 一次导出多种文件

```sh
python skills/svg-picker/scripts/pick.py "微信" "simple:GitHub" "lucide:相机" --size 128 --png --react --preview --zip
python skills/svg-picker/scripts/pick.py --input "logo.svg" --ico --png --size 512
python skills/svg-picker/scripts/pick.py --input "assets/logos" --recursive --compress --out "exports/min"
python skills/svg-picker/scripts/pick.py "微信" "GitHub" "Figma" "React" --wall --columns 2 --cell 232x140 --gap 34 --background "#ffffff" --png --zip
```

`--input` 可重复。文件夹默认只读第一层，递归时跳过输出文件夹、版本库、虚拟环境和 node_modules。本地 SVG 上限 5 MB，普通网络图标上限 2 MB。输出默认在 `svg-icons/`，建议每批用独立的 `--out`。同名不同内容自动改名，原文件保持不变。默认墙背景透明。图标自身的实色底不会自动消失。

`--size 320x180` 可指定矩形。缩放保留比例，统一的是画布，素材原有的留白会保留。无尺寸的文件需要有效 viewBox。ICO 采用七个固定分辨率。SVG 墙通过内嵌图像隔离各图标的样式，浏览器可直接使用，处理原始单图时请保留单图文件。

### 在 React 中使用

```jsx
import LucideCameraDefault from "./svg-icons/LucideCameraDefault.jsx";

export function CameraButton() {
  return <button aria-label="拍照"><LucideCameraDefault width={24} height={24} aria-hidden /></button>;
}
```

含 ID 的图标使用 [React 18+ 的 useId](https://react.dev/reference/react/useId)，让组件实例之间的渐变和裁切引用彼此独立。内嵌样式表需要先转成行内样式。动态 SVG、外链图片和脚本超出工具支持范围。对静态文件执行基础检查，导入陌生文件时仍应审查其内容。

## 结果和排错

- 标准输出为 JSON。成功项有 `file` 和 `exports`。退出码 0 表示成功，1 表示有缺失或转换失败，2 表示参数或整体错误。即使某个版本缺失，也会交付其他成功项。缺少渲染库时先按上面步骤安装，再重新导出需要的格式。
- 默认 PNG 为 512 方形。预览、转换或打包会保留 `sources.json`，包含来源、文件名、许可提示和可用的品牌规范。仅使用 `--zip` 时清单位于包内。精简压缩可能节省 0 字节，工具不对路径坐标做有损舍入。
- 在线目录缓存六小时，可用 `--refresh` 立即刷新。脚本只请求公开图标和目录，网络服务方可见图标路径。只有本地输入时不发起网络请求。
- 在仓库根目录执行 `python -B -m unittest discover -s tests -v` 运行离线测试。未安装可选渲染库时二进制格式测试会跳过。

## 来源及许可

网页中文采用 [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc)，英文与数字采用 [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope)。两款字体均由本站托管，采用 SIL Open Font License 1.1，随附 [Noto Sans SC 许可](docs/fonts/OFL-NotoSansSC.txt) 和 [Manrope 许可](docs/fonts/OFL-Manrope.txt)。

自写代码与说明采用 [MIT](LICENSE)。在[在线图标库](https://taorobotics.github.io/svg-picker/)点击图标名称可查看出处，页尾可下载完整来源清单。Skill 安装包按需从上游取图。每个品牌的标志及素材有各自的授权和使用要求。

网页版的扩展图标来自 [@thesvg/icons 4.1.10](https://www.npmjs.com/package/@thesvg/icons/v/4.1.10)、[@lobehub/icons-static-svg 1.107.0](https://www.npmjs.com/package/@lobehub/icons-static-svg/v/1.107.0) 和 [lucide-static 1.96.0](https://www.npmjs.com/package/lucide-static/v/1.96.0)。新增的 theSVG 条目仅选用该版本标为 CC0-1.0 的图标。使用前仍需核对品牌规范。

<details>
<summary>维护者如何重建在线图库</summary>

安装 `skills/svg-picker/requirements.txt` 中的依赖，在仓库根目录运行 `python tools/build_catalog.py`。脚本下载固定版本、校验归档并生成 `docs/catalog/`。常用中文别名见 [tools/search.txt](tools/search.txt)，新增国内图标的来源和搜索词见 [tools/domestic.txt](tools/domestic.txt)。运行 `python -m http.server 8000 --directory docs` 后打开 [本地预览](http://localhost:8000/)。

更新界面文字或新增中文品牌后，可按 [字体构建脚本](tools/build_fonts.py) 开头的版本说明准备字体，运行 `python tools/build_fonts.py FONT_DIR` 重新生成网页字体子集。浏览器也会使用系统字体补齐缺字。

</details>

- 在线国内分类新增的彩色标志来自 [SVGLOGO](https://github.com/HeyHuazi/SVGLOGO#版权声明)，仅供学习与参考。该项目的 MIT 许可不涵盖各品牌的商标权，使用前请核对授权。
- 线框图标来自 [Arcticons](https://github.com/Arcticons-Team/Arcticons)，采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。剪影图标来自 [nullice 的 NViconsLib](https://github.com/nullice/NViconsLib_Silhouette)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。请保留署名及适用的许可信息。
- 银联和财付通图标来自 [Payment Webfont China](https://github.com/orzFly/payment-webfont-cn)，请留意项目的商标声明。
- [腾讯 TDesign](https://github.com/Tencent/tdesign-icons) 和 [Lobe Icons](https://github.com/lobehub/lobe-icons) 提供国内目录中的界面和 AI 品牌图标。下载这些图标时请保留对应的 [TDesign 许可](skills/svg-picker/scripts/LICENSE-tdesign.txt) 和 [Lobe Icons 许可](skills/svg-picker/scripts/LICENSE-lobe.txt)。
- [抖音横版标志](https://lf3-static.bytednsdoc.com/obj/eden-cn/ulkphgeh7nuvspognuhbo/douyin_web/img/images/logo-horizontal.svg) 按需从品牌站点的静态资源服务读取，品牌标志不适用本项目的 MIT 许可。
- [theSVG](https://github.com/glincker/thesvg) 提供品牌及云服务目录，也有自己的 [官方 Skill](https://github.com/glincker/thesvg/tree/main/skills/thesvg)。请核对[各项许可](https://github.com/glincker/thesvg/blob/main/LICENSING.md)。
- [Simple Icons](https://github.com/simple-icons/simple-icons) 提供单色品牌图标，请参阅[品牌声明](https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md)。
- [Lucide](https://lucide.dev/license) 提供界面图标。工具随对应导出文件附上 [Lucide 和 Feather 许可文本](skills/svg-picker/scripts/LICENSE-lucide.txt)，再次分发时请保留。

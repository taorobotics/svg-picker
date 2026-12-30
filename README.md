<p align="center">
  <a href="https://svg.quizwink.com/">
    <img src=".github/readme/cover.svg" width="1200" alt="SVG Picker · 在线图标库与 Agent Skill">
  </a>
</p>

<p align="center">
  <strong>简体中文</strong> &nbsp;·&nbsp; <a href="i18n/README.zh-Hant.md" lang="zh-Hant">繁體中文</a> &nbsp;·&nbsp; <a href="i18n/README.en.md" lang="en">English</a> &nbsp;·&nbsp; <a href="i18n/README.ja.md" lang="ja">日本語</a>
</p>

<p align="center">
  <strong>在线图标库</strong>　6,711 个 SVG 图标，免登录、免安装。<br>
  <strong>SVG Picker Skill</strong>　让 AI 助手批量生成 PNG、ICO、React 组件和 Logo 墙。
</p>

<p align="center">
  <a href="https://svg.quizwink.com/"><img src=".github/readme/library-zh.svg" width="132" alt="打开图标库"></a>
  &nbsp;
  <a href="#install-prompt"><img src=".github/readme/install-zh.svg" width="132" alt="安装 Skill"></a>
  &nbsp;
  <a href="https://skillhub.cn/skills/@user_38743366/taorobotics-svg-picker"><img src=".github/readme/skillhub.svg" width="132" alt="在腾讯 SkillHub 查看 SVG Picker"></a>
</p>

<p align="center">
  <strong>在线体验地址</strong> &ensp; <a href="https://svg.quizwink.com/"><code>https://svg.quizwink.com/</code></a>
</p>

<p align="center">
  <a href="#赞助商">赞&#8288;助&#8288;商</a> &emsp; <a href="#在线图标库">图&#8288;标&#8288;库</a> &emsp; <a href="#安装">安&#8288;装&nbsp;Skill</a> &emsp; <a href="#提示词">提&#8288;示&#8288;词</a> &emsp; <a href="#命令行用法">命&#8288;令&#8288;行</a> &emsp; <a href="#结果和排错">排&#8288;错</a> &emsp; <a href="#来源及许可">许&#8288;可</a> &emsp; <a href="#contact">联系与关注</a> &emsp; <a href="#support">打赏支持</a>
</p>

<a name="install-prompt"></a>

## <a name="安装" href="#安装"><img src=".github/readme/headings/zh/install-skill.svg" alt="安装 SVG Picker Skill"></a>

请将提示词发给能访问 GitHub、安装 Skill 并运行 Python 的 AI 助手。如果无法直接安装，请展开下方对应平台的教程。

**01　安装 Skill**

```text
请从以下地址安装 svg-picker Skill。按当前 AI 助手支持的方式安装，按需在独立环境中安装依赖，并验证能否使用。若已有同名 Skill，请先告知我，不要覆盖。
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
```

**02　试用 Skill**

```text
请用 SVG Picker Skill 查找 GitHub、Figma 和 Notion 的 SVG 图标，附上来源清单并打包成 ZIP。
```

[更多提示词](#提示词)　·　[官网安装指南](https://svg.quizwink.com/#skill)

### 按平台安装

步骤依据各平台官方文档整理，尚未逐端实测。脚本需要 Python，在线取图需要联网权限。导出 PNG、ICO 还需安装下方的可选依赖。

<details>
<summary><strong>Codex</strong></summary>

[标准版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文档](https://developers.openai.com/codex/skills/)

解压标准版 ZIP，将 `svg-picker` 文件夹放入 `~/.agents/skills/`。在新对话中试用。Codex CLI 和 IDE 扩展也可用 `$svg-picker` 指定技能。

请确认 Windows 上的文件路径为 `%USERPROFILE%\.agents\skills\svg-picker\SKILL.md`。

</details>

<details>
<summary><strong>Claude Code</strong></summary>

[标准版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文档](https://code.claude.com/docs/en/skills)

解压标准版 ZIP，将 `svg-picker` 文件夹放入 `~/.claude/skills/`。在新会话里输入 `/svg-picker` 和任务描述。

</details>

<details>
<summary><strong>Cursor</strong></summary>

[标准版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文档](https://cursor.com/docs/context/skills)

解压标准版 ZIP，将 `svg-picker` 文件夹放到项目的 `.cursor/skills/` 目录里。重新打开项目，在 Agent 对话中选择技能或发送试用提示词。

</details>

<details>
<summary><strong>ChatGPT</strong></summary>

[标准版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文档](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

如果工作区允许上传，在 Skills 中点 Add，选择 Upload from your computer，按提示上传标准版技能包。需要启用 Python，在线查图还需要联网权限。

</details>

<details>
<summary><strong>Google Antigravity</strong></summary>

[标准版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文档](https://antigravity.google/docs/skills/)

解压标准版 ZIP，将 `svg-picker` 文件夹放入项目的 `.agents/skills/`。在该项目的新对话中发送试用提示词。

</details>

<details>
<summary><strong>腾讯 WorkBuddy</strong></summary>

[标准版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文档](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

在腾讯 SkillHub 打开 SVG Picker，按提示安装到本地 Agent。也可在 WorkBuddy 的「技能」中选择「添加技能」和「上传技能」，按提示导入标准版，确认已启用。

[SkillHub](https://skillhub.cn/skills/@user_38743366/taorobotics-svg-picker)　·　也可复制这段指令安装。

```text
请根据 https://skillhub.cn/install/skillhub.md，安装 @user_38743366/taorobotics-svg-picker。
```

</details>

<details>
<summary><strong>豆包工作</strong></summary>

[豆包版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill-root-v2.2.0.zip)　·　[官方文档](https://docs.volcengine.com/docs/veknow-private/knowledge-compilation-skill-guide?lang=zh)

在豆包工作电脑端打开「插件·技能」，依次选择「添加」「上传技能」。直接上传豆包版 ZIP，无需解压。请在管理页确认已出现 `svg-picker`。

两种 ZIP 的内容相同。标准版包含一层 `svg-picker/` 文件夹，豆包版把 `SKILL.md` 和 `scripts/` 直接放在 [ZIP 根目录](https://open.doubao.com/document/doubao-developer-guide/skill-integration-guide)。

</details>

<details>
<summary><strong>Claude.ai</strong></summary>

[标准版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文档](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

启用代码执行和文件创建，在 Claude 的技能列表中选择上传，按提示导入标准版 ZIP。确认已启用 SVG Picker。

</details>

<details>
<summary><strong>Gemini Apps</strong></summary>

[标准版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文档](https://support.google.com/gemini/answer/18977944?hl=en)

解压标准版 ZIP，将 `LICENSE` 改名为 `LICENSE.txt`。在 Skills 中选择 Create，再点 Upload，上传含 `SKILL.md` 的 `svg-picker` 文件夹，确认创建。脚本无法联网时请使用本地图标。

</details>

<details>
<summary><strong>Python 环境与可选导出依赖</strong></summary>

查询、下载、改尺寸、压缩、生成 JSX、SVG 墙和离线预览需要 Python 3.9+。PNG、ICO 和 PNG 墙需要 Python 3.10+ 与 [resvg-py](https://pypi.org/project/resvg-py/0.6.0/)。无需图标 API Key、Node.js、浏览器扩展或自建服务。

要启用全部功能，在安装后的 `svg-picker` 文件夹中执行一次。可按环境把 `python` 换成 `python3` 或 `py -3`。私有目录 `.runtime` 仅供本机使用。

```sh
python -m pip install --only-binary=:all: --target .runtime -r requirements.txt
```

</details>

只想搜索或下载 SVG？直接打开[在线图标库](https://svg.quizwink.com/)，无需安装。

## <a name="赞助商" href="#赞助商"><img src=".github/readme/headings/zh/sponsors.svg" alt="赞助商"></a>

<table>
  <tr>
    <td align="center" valign="top" width="50%">
      <a href="https://shop.linoroute.com/"><img src="docs/linoroute-membership.svg" width="520" alt="LinoRoute · AI 会员代充"></a>
      <h3>AI 会员代充</h3>
      开通或续费 ChatGPT、Claude、Gemini 会员<br>在官网或 App 使用<br>
      <sub>暂不支持在中国大陆购买或使用。</sub>
    </td>
    <td align="center" valign="top" width="50%">
      <a href="https://linoroute.com/"><img src="docs/linoroute-gateway.svg" width="520" alt="LinoRoute · AI API 中转站"></a>
      <h3>AI API 中转站</h3>
      一个接口调用 GPT、Claude、Gemini 等模型<br>按实际用量计费<br>
      <sub>调用 API 无需订阅 AI 会员。</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><a href="https://shop.linoroute.com/"><img src=".github/readme/plans-zh.svg" width="132" alt="查看会员套餐"></a></td>
    <td align="center"><a href="https://linoroute.com/"><img src=".github/readme/api-zh.svg" width="132" alt="查看接入方式"></a></td>
  </tr>
</table>

<p align="center"><sub>两项 LinoRoute 服务均由 SVG Picker 作者运营。</sub></p>

## <a name="在线图标库" href="#在线图标库"><img src=".github/readme/headings/zh/library.svg" alt="在线图标库"></a>

支持简体中文、繁体中文、英语和日语。按 <kbd>/</kbd> 搜索，点图标多选，点名称查看大图和来源。

<p align="center">
  <a href="https://svg.quizwink.com/?category=brands">品牌&nbsp;<strong>4,499</strong></a> &ensp; <a href="https://svg.quizwink.com/?category=cn">国内品牌&nbsp;<strong>364</strong></a> &ensp; <a href="https://svg.quizwink.com/?category=ai">AI&nbsp;<strong>348</strong></a> &ensp; <a href="https://svg.quizwink.com/?category=lucide">UI&nbsp;<strong>2,212</strong></a>
</p>

[![在 SVG Picker 中搜索、预览、复制和下载图标](docs/preview.png)](https://svg.quizwink.com/)

<details>
<summary><strong>搜索、跨页下载和透明背景</strong></summary>

- 试试“B站”“微信支付”“拼多多”“飞书”“工行”或“Cursor”。可按分类和来源筛选。数量按 SVG 文件统计，品牌可有多个版本，国内品牌和 AI 与其他分类有重叠。
- 点卡片上的复制按钮获取代码。单张下载得到 SVG，多张得到 ZIP，附来源清单和适用的许可文件。
- 每页最多 48 个图标。“下载本页”只取当前页，“下载所选”保留跨页勾选。点“已选”查看，点“返回图库”恢复筛选、关键词和页码。
- 选择网格底检查透明区域。智能衬底仅影响预览，切换界面主题会保留手动设置的底色。标注“线框”或“剪影”的图标由社区绘制。
- 完整图库需要在线访问。双击仓库里的 `docs/index.html` 只能浏览 52 个内嵌样例。Skill 生成的 `preview.html` 可离线浏览本次下载的图标。

</details>

## <a name="提示词" href="#提示词"><img src=".github/readme/headings/zh/prompts.svg" alt="提示词"></a>

先挑一个任务，把对应的提示词发给 AI。处理本地文件时，一起上传原图或写明文件路径。

**打包品牌 Logo**

```text
用 SVG Picker 找到 GitHub、Figma 和 Notion 的 SVG，
附上来源清单，打包成 ZIP。
```

**导出透明 PNG**

```text
用 SVG Picker 把我上传的 SVG 等比缩放，
居中放到 512×512 的透明画布上，导出 PNG，保留原图。
```

**生成 React 组件**

```text
用 SVG Picker 把这个 SVG 转成 React JSX 组件，
支持传入颜色和尺寸，附一个使用示例。
```

**试做一张合作伙伴 Logo 墙**　将品牌名换成自己的清单即可。

```text
用 SVG Picker Skill 做一张白底 Logo 墙。
按以下顺序，每行 5 个。
OpenAI、Claude、Gemini、GitHub、Figma、
Google、Apple、Microsoft、Notion、Stripe、
YouTube、Instagram、Spotify、
Discord、simple:Vercel。
给我整张 SVG 和 PNG，保留单图及来源清单。
```

<p align="center">
  <img src="docs/global-logos.png" width="600" alt="由 SVG Picker 生成的 15 个品牌 Logo，按三行五列排列">
</p>

**更多示例**　展开后可直接复制。品牌容易混淆时，补一句“找不到就列出缺失项，不要用别的品牌替代”。

<details>
<summary><strong>查找图标</strong> · 文章配图、支付页、多图库比对、字标和云服务</summary>

Skill 可跨图库搜索。用 `thesvg:` 找品牌和云服务，`cn:` 查内置的 27 个国内品牌条目，`simple:` 找单色标志，`lucide:` 找界面图标。网页版的国内分类聚合了更多来源。

**文章配图**

```text
用 SVG Picker Skill 找 OpenAI、Claude、Gemini、
Google、Apple 和 Microsoft 的 SVG。
分别保存到 article-logos，附来源清单，打包成 ZIP。
```

**支付页**

```text
用 SVG Picker Skill 找微信支付、微信小程序、抖音、TikTok 和 Stripe。
微信支付选带勾的版本，抖音选带中文的横版。
保留 SVG，再导出 128×128 PNG 和预览页。
```

**多图库比对**

```text
用 SVG Picker Skill 跨图库搜索 GitHub 和 Notion。
每个图库每个词最多取一个候选，保留来源。
放到同一个离线预览页，让我挑选并下载。
```

**品牌字标**

```text
用 SVG Picker Skill 列出 GitHub 的版本，分别下载 theSVG
的 wordmark 字标和默认图形版，告诉我文件名。
找不到指定版本时列出可选项。
```

**云服务架构图**

```text
用 SVG Picker Skill 获取 AWS Lambda 和 Amazon S3 服务图标，
再从 Lucide 找一个向右箭头，打包 SVG 和来源清单。
请勿用亚马逊购物网站的 Logo 代替云服务图标。
```

</details>

<details>
<summary><strong>交付开发素材</strong> · 透明 PNG、favicon 和 React 组件</summary>

**透明 PNG**

```text
用 SVG Picker Skill 给我微信的原始 SVG 和一张 512×512 PNG。
保持比例和透明区域，给我两个文件链接。
```

**网站 favicon**

```text
用 SVG Picker Skill 把 public/logo.svg 转为 favicon.ico。
包含 16、24、32、48、64、128、256 像素七档尺寸。
保存到 exports/favicon，保留原图。
```

**React 组件**

```text
用 SVG Picker Skill 从 Lucide 获取搜索、设置和下载图标。
统一为 24×24，分别生成可传 props 的 React JSX 组件。
放到 exports/ui，附一个导入和使用示例。
```

</details>

<details>
<summary><strong>批量处理</strong> · 统一画布、压缩目录和深浅两套 Logo 墙</summary>

**统一画布**

```text
用 SVG Picker Skill 处理 assets/logos 和子目录里的 SVG。
等比缩放、居中到 128×128 的透明画布上。
导出 SVG 和 PNG 到 exports/logos，保留原文件。
```

**批量压缩**

```text
用 SVG Picker Skill 递归压缩 assets/icons 里的 SVG。
另存到 exports/min，保留原文件。
告诉我处理数量、节省的字节数和失败清单。
```

**深浅两套 Logo 墙**

```text
用 SVG Picker Skill 把 GitHub、Apple、通义千问排成一行。
分别用 #FFFFFF 和 #111827 作底色，自动选适配版本。
两套分别存到 light 和 dark，各附预览页和 PNG。
```

</details>

## <a name="命令行用法" href="#命令行用法"><img src=".github/readme/headings/zh/cli.svg" alt="命令行用法"></a>

在仓库根目录运行。若已进入安装目录，改用 `scripts/pick.py`。

```sh
python skills/svg-picker/scripts/pick.py "微信" "GitHub" "Figma" --preview
```

| 任务 | 常用参数 |
| --- | --- |
| 跨图库搜索并预览 | `--search --limit 3 --preview` |
| 保留原始 SVG，另存 512×512 PNG | `--png` |
| 网站图标 / React 组件 | `--ico` / `--react` |
| 统一画布 / 压缩目录 | `--size 128` / `--input assets --recursive --compress` |
| 每行五个的 Logo 墙 | `--wall --columns 5 --png` |
| 离线预览 / 打包全部输出 | `--preview` / `--zip` |

搜索和转换分两步完成。先用 `--search --preview` 选图，再去掉 `--search`，指定图标和导出参数。

<details>
<summary><strong>先看图，再选来源</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "微信" "相机" --search --limit 1 --preview
python skills/svg-picker/scripts/pick.py "GitHub" --list
python skills/svg-picker/scripts/pick.py "GitHub" --variant dark --links
```

`--search` 默认查四个目录，仅返回文字信息。加 `--preview` 会下载候选到本地，`--limit` 是每词每库的数量上限。预览页只含本次下载项。可在本地打开并离线筛选，浏览器限制剪贴板时会弹出可复制的代码。勾选导出的是 SVG 和对应来源，完整转换结果用脚本的 `--zip`。

指定 `cn:`、`thesvg:`、`simple:` 或 `lucide:` 前缀可以在同一批里混用不同图库。省略前缀时，内置国内品牌按名称匹配，其余品牌通常从 theSVG 获取。指定版本与来源不匹配时，工具返回可选项，不会擅自更换品牌。

</details>

<details>
<summary><strong>国内品牌和背景适配</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "抖音" "微信支付" "微信小程序" "企业微信" "通义千问" --wall --theme dark --preview --png --zip --out dark
python skills/svg-picker/scripts/pick.py "抖音" "即梦" "腾讯混元" "通义千问" --wall --background "#ffffff" --png --out light
python skills/svg-picker/scripts/pick.py "微信支付" "小程序" --library cn --variant outline
python skills/svg-picker/scripts/pick.py "cn:通义千问" "腾讯元宝" "魔搭" --preview
```

国内目录有 27 个条目，收录名称、版本和固定的来源路径。使用 `--library cn --search` 加关键词可以离线查这个目录，下载新图标需要联网。抖音提供带中文字的横版标志。微信支付、微信小程序等 11 项来自 TDesign，可选 `outline`。即梦、腾讯混元、通义千问等 15 项来自 Lobe Icons，可选 `mono`。通义千问的自动明暗版走 theSVG，想用彩色版请指定 `cn:通义千问`。详见[名称和版本清单](skills/svg-picker/scripts/china.py)。

| 用法 | 结果 |
| --- | --- |
| 默认 `--theme auto` | 根据实际底色选适配版本。透明墙按浅色页面判断。单独取图且没说背景时保留图库默认版。 |
| `--theme dark` 或 `--theme light` | 指定目标主题。墙默认用深蓝黑或白色，若需要透明墙可加 `--background transparent`。 |
| `--background "#182032"` | 使用指定的六位色值生成墙，按底色亮度选版本。只导出单图时也可指定使用环境。 |
| `--theme original` | 不自动切换版本、设置前景色或添加衬底。预览默认关闭智能衬底。 |

明确指定的 `--variant` 优先。当自动选择的版本下载失败，脚本会尝试同品牌的默认版本，并记录 `warning`。TDesign 和 Lucide 的可变色图标在暗底设为白色。对比度不足时，仅在墙和预览中增加衬底，单图不加底。清单中的 `display.backplate` 是建议的展示底色。预览页可以关闭“智能衬底”对比，透明网格始终显示真实透明边缘。切换预览背景不会改写下载文件。

安装依赖后，工具通过 resvg-py 和 Pillow 在本地采样可见像素。未安装时按简单填充色估算，复杂渐变、样式、半透明边缘仍需预览复核。

</details>

<details>
<summary><strong>一次导出多种文件</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "微信" "simple:GitHub" "lucide:相机" --size 128 --png --react --preview --zip
python skills/svg-picker/scripts/pick.py --input "logo.svg" --ico --png --size 512
python skills/svg-picker/scripts/pick.py --input "assets/logos" --recursive --compress --out "exports/min"
python skills/svg-picker/scripts/pick.py "微信" "GitHub" "Figma" "React" --wall --columns 2 --cell 232x140 --gap 34 --background "#ffffff" --png --zip
```

`--input` 可重复。文件夹默认只读第一层，递归时跳过输出文件夹、版本库、虚拟环境和 node_modules。本地 SVG 上限 5 MB，普通网络图标上限 2 MB。输出默认在 `svg-icons/`，建议每批用独立的 `--out`。同名不同内容自动改名，原文件保持不变。默认墙背景透明。图标自身的实色底不会自动消失。

`--size 320x180` 可指定矩形。缩放保留比例，统一的是画布，素材原有的留白会保留。无尺寸的文件需要有效 viewBox。ICO 采用七个固定分辨率。SVG 墙通过内嵌图像隔离各图标的样式，浏览器可直接使用，处理原始单图时请保留单图文件。

</details>

<details>
<summary><strong>在 React 中使用</strong></summary>

```jsx
import LucideCameraDefault from "./svg-icons/LucideCameraDefault.jsx";

export function CameraButton() {
  return <button aria-label="拍照"><LucideCameraDefault width={24} height={24} aria-hidden /></button>;
}
```

含 ID 的图标使用 [React 18+ 的 useId](https://react.dev/reference/react/useId)，让组件实例之间的渐变和裁切引用彼此独立。内嵌样式表需要先转成行内样式。动态 SVG、外链图片和脚本超出工具支持范围。对静态文件执行基础检查，导入陌生文件时仍应审查其内容。

</details>

## <a name="结果和排错" href="#结果和排错"><img src=".github/readme/headings/zh/help.svg" alt="结果和排错"></a>

- **运行状态**　标准输出为 JSON。成功项有 `file` 和 `exports`。退出码 0 表示成功，1 表示有缺失或转换失败，2 表示参数或整体错误。即使某个版本缺失，也会交付其他成功项。缺少渲染库时先按上面步骤安装，再重新导出需要的格式。
- **导出**　PNG 默认为 512×512。预览、转换或打包会保留 `sources.json`，包含来源、文件名、许可提示和可用的品牌规范。ZIP 内含清单，国内目录的图标还会单独保存清单。精简压缩可能节省 0 字节，工具不对路径坐标做有损舍入。
- **缓存**　在线目录缓存六小时，可用 `--refresh` 立即刷新。脚本只请求公开图标和目录，网络服务方可见图标路径。只有本地输入时不发起网络请求。
- **测试**　在仓库根目录执行 `python -B -m unittest discover -s tests -v` 运行离线测试。未安装可选渲染库时二进制格式测试会跳过。

## <a name="来源及许可" href="#来源及许可"><img src=".github/readme/headings/zh/licenses.svg" alt="来源及许可"></a>

本项目的原创代码与说明采用 [MIT](LICENSE)。每个品牌的标志和素材有各自的使用要求。点图标名称查看出处，或在[图标库](https://svg.quizwink.com/)页尾下载来源清单。

<details>
<summary><strong>图库、字体与授权说明</strong></summary>

网页版的扩展图标来自 [@thesvg/icons 4.1.10](https://www.npmjs.com/package/@thesvg/icons/v/4.1.10)、[@lobehub/icons-static-svg 1.107.0](https://www.npmjs.com/package/@lobehub/icons-static-svg/v/1.107.0) 和 [lucide-static 1.96.0](https://www.npmjs.com/package/lucide-static/v/1.96.0)。新增的 theSVG 条目仅选用该版本标为 CC0-1.0 的图标。使用前仍需核对品牌规范。

- 在线国内分类新增的彩色标志来自 [SVGLOGO](https://github.com/HeyHuazi/SVGLOGO#版权声明)，仅供学习与参考。该项目的 MIT 许可不涵盖各品牌的商标权，使用前请核对授权。
- 线框图标来自 [Arcticons](https://github.com/Arcticons-Team/Arcticons)，采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。剪影图标来自 [nullice 的 NViconsLib](https://github.com/nullice/NViconsLib_Silhouette)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。请保留署名及适用的许可信息。
- 银联和财付通图标来自 [Payment Webfont China](https://github.com/orzFly/payment-webfont-cn)，请留意项目的商标声明。
- [腾讯 TDesign](https://github.com/Tencent/tdesign-icons) 和 [Lobe Icons](https://github.com/lobehub/lobe-icons) 提供国内目录中的界面和 AI 品牌图标。下载这些图标时请保留对应的 [TDesign 许可](skills/svg-picker/scripts/LICENSE-tdesign.txt) 和 [Lobe Icons 许可](skills/svg-picker/scripts/LICENSE-lobe.txt)。
- [抖音横版标志](https://lf3-static.bytednsdoc.com/obj/eden-cn/ulkphgeh7nuvspognuhbo/douyin_web/img/images/logo-horizontal.svg) 按需从品牌站点的静态资源服务读取，品牌标志不适用本项目的 MIT 许可。
- [theSVG](https://github.com/glincker/thesvg) 提供品牌及云服务目录，也有自己的 [官方 Skill](https://github.com/glincker/thesvg/tree/main/skills/thesvg)。请核对[各项许可](https://github.com/glincker/thesvg/blob/main/LICENSING.md)。
- [Simple Icons](https://github.com/simple-icons/simple-icons) 提供单色品牌图标，请参阅[品牌声明](https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md)。
- [Lucide](https://lucide.dev/license) 提供界面图标。工具随对应导出文件附上 [Lucide 和 Feather 许可文本](skills/svg-picker/scripts/LICENSE-lucide.txt)，再次分发时请保留。

网页中文采用 [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc)，英文与数字采用 [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope)。两款字体均由本站托管，采用 SIL Open Font License 1.1，随附 [Noto Sans SC 许可](docs/fonts/OFL-NotoSansSC.txt) 和 [Manrope 许可](docs/fonts/OFL-Manrope.txt)。

本页的章节标题采用[思源黑体](https://github.com/adobe-fonts/source-han-sans) Heavy 和 Manrope ExtraBold，由[标题生成脚本](tools/build_headings.py)将字形转为 SVG 路径。

</details>

<details>
<summary><strong>维护者如何重建在线图库</strong></summary>

安装 `skills/svg-picker/requirements.txt` 中的依赖，在仓库根目录运行 `python tools/build_catalog.py`。脚本下载固定版本、校验归档并生成 `docs/catalog/`。常用中文别名见 [tools/search.txt](tools/search.txt)，新增国内图标的来源和搜索词见 [tools/domestic.txt](tools/domestic.txt)。运行 `python -m http.server 8000 --directory docs` 后打开 [本地预览](http://localhost:8000/)。

更新界面文字或新增中文品牌后，可按 [字体构建脚本](tools/build_fonts.py) 开头的版本说明准备字体，运行 `python tools/build_fonts.py FONT_DIR` 重新生成网页字体子集。浏览器也会使用系统字体补齐缺字。

</details>

## <a name="contact" href="#contact"><img src=".github/readme/headings/zh/contact.svg" alt="联系与关注"></a>

关注公众号获取项目更新。加好友请优先使用主微信，主微信无法添加时可用备用微信。

<table>
  <tr>
    <th align="center" width="256">公众号</th>
    <th align="center" width="256">主微信</th>
    <th align="center" width="256">备用微信</th>
  </tr>
  <tr>
    <td align="center" valign="middle"><a href="docs/qrcodes/wechat-official.png"><img src="docs/qrcodes/wechat-official.png" width="172" alt="公众号"></a></td>
    <td align="center" valign="middle"><a href="docs/qrcodes/wechat.jpg"><img src="docs/qrcodes/wechat.jpg" width="214" alt="主微信"></a></td>
    <td align="center" valign="middle"><a href="docs/qrcodes/wechat-backup.jpg"><img src="docs/qrcodes/wechat-backup.jpg" width="214" alt="备用微信"></a></td>
  </tr>
</table>

## <a name="support" href="#support"><img src=".github/readme/headings/zh/support.svg" alt="打赏支持"></a>

以下两个二维码仅用于自愿打赏。感谢你的支持。

<table>
  <tr>
    <th align="center" width="384">微信打赏</th>
    <th align="center" width="384">支付宝打赏</th>
  </tr>
  <tr>
    <td align="center" valign="middle"><a href="docs/qrcodes/wechat-pay.png"><img src="docs/qrcodes/wechat-pay.png" width="286" alt="微信打赏"></a></td>
    <td align="center" valign="middle"><a href="docs/qrcodes/alipay.jpg"><img src="docs/qrcodes/alipay.jpg" width="262" alt="支付宝打赏"></a></td>
  </tr>
</table>

---

<p align="center">
  <a href="https://svg.quizwink.com/"><strong>在线图标库</strong></a> &nbsp;·&nbsp; <a href="#安装">安装 Skill</a> &nbsp;·&nbsp; <a href="#提示词">复制提示词</a> &nbsp;·&nbsp; <a href="https://github.com/taorobotics/svg-picker/releases">版本记录</a> &nbsp;·&nbsp; <a href="LICENSE">MIT</a>
</p>

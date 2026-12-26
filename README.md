# SVG Picker 2.1 · SVG 工具箱

[下载安装包](https://github.com/taorobotics/svg-picker/releases/latest/download/svg-picker-skill.zip) · [版本说明](https://github.com/taorobotics/svg-picker/releases) · [MIT 许可](LICENSE)

在 Codex 里找图标、改尺寸、导出文件。可查国内品牌目录、theSVG、Simple Icons 和 Lucide，也可以完全离线处理自己的静态 SVG。

> 用 `$svg-picker` 找抖音、微信支付、微信小程序、企业微信和通义千问，做一张深色背景的 Logo 墙，再给我一份离线预览。

> 把项目里 assets/logos 的 SVG 统一成 128×128，导出透明 PNG 和 React 组件，另存到 exports，附来源清单和 ZIP。

![SVG Picker 离线选择器，可搜索、筛选、切换背景并打包所选图标](docs/preview.png)

## 安装

可以把这句话发给 Codex 安装。

```text
请从 https://github.com/taorobotics/svg-picker 的 skills/svg-picker 目录安装 SVG Picker，并为它安装 requirements.txt 中的可选依赖。
```

也可以手动安装。

1. 下载 [svg-picker-skill.zip](https://github.com/taorobotics/svg-picker/releases/latest/download/svg-picker-skill.zip) 并解压。若从源码安装，取出 [skills/svg-picker](skills/svg-picker) 文件夹。
2. 将整个 `svg-picker` 文件夹放入 `~/.agents/skills/`，确认路径为 `~/.agents/skills/svg-picker/SKILL.md`。Windows 路径是 `%USERPROFILE%\.agents\skills\svg-picker\SKILL.md`。旧用户在原位置更新同名技能，保留自己的别名设置，避免安装两份。
3. 在 Codex 新对话中输入上面的请求。如果暂未发现技能，重启客户端。其他安装位置见 [Codex 技能文档](https://developers.openai.com/codex/skills/)。

**环境**　查询、下载、改尺寸、压缩、生成 JSX、SVG 墙和离线预览需要 Python 3.9+。PNG、ICO 和 PNG 墙使用 Python 3.10+ 与 [resvg-py](https://pypi.org/project/resvg-py/0.6.0/)。无需图标 API Key、自建服务、Node.js 或浏览器扩展。

要启用全部功能，在安装后的 `svg-picker` 文件夹中运行一次下方命令。也可以让 Codex 代为执行。私有目录 `.runtime` 只供当前机器使用。

```sh
python -m pip install --only-binary=:all: --target .runtime -r requirements.txt
```

命令中的 `python` 可按环境换成 `python3` 或 `py -3`。下方示例从源码仓库根目录运行。若在安装目录执行，脚本路径改为 `scripts/pick.py`。

## 八个常用任务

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

项目是独立客户端，自写代码与说明采用 [MIT](LICENSE)。源码和安装包均不捆绑品牌图库。每个品牌的标志及素材有各自的授权和使用要求。

- [腾讯 TDesign](https://github.com/Tencent/tdesign-icons) 和 [Lobe Icons](https://github.com/lobehub/lobe-icons) 提供国内目录中的界面和 AI 品牌图标。下载这些图标时请保留对应的 [TDesign 许可](skills/svg-picker/scripts/LICENSE-tdesign.txt) 和 [Lobe Icons 许可](skills/svg-picker/scripts/LICENSE-lobe.txt)。
- [抖音横版标志](https://lf3-static.bytednsdoc.com/obj/eden-cn/ulkphgeh7nuvspognuhbo/douyin_web/img/images/logo-horizontal.svg) 按需从品牌站点的静态资源服务读取，品牌标志不适用本项目的 MIT 许可。
- [theSVG](https://github.com/glincker/thesvg) 提供品牌及云服务目录，也有自己的 [官方 Skill](https://github.com/glincker/thesvg/tree/main/skills/thesvg)。请核对[各项许可](https://github.com/glincker/thesvg/blob/main/LICENSING.md)。
- [Simple Icons](https://github.com/simple-icons/simple-icons) 提供单色品牌图标，请参阅[品牌声明](https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md)。
- [Lucide](https://lucide.dev/license) 提供界面图标。工具随对应导出文件附上 [Lucide 和 Feather 许可文本](skills/svg-picker/scripts/LICENSE-lucide.txt)，再次分发时请保留。

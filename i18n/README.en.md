<p align="center">
  <a href="https://svg.quizwink.com/?lang=en">
    <img src="../.github/readme/cover.svg" width="1200" alt="SVG Picker · Online icon library and Agent Skill">
  </a>
</p>

<p align="center">
  <a href="../README.md" lang="zh-Hans">简体中文</a> &nbsp;·&nbsp; <a href="README.zh-Hant.md" lang="zh-Hant">繁體中文</a> &nbsp;·&nbsp; <strong>English</strong> &nbsp;·&nbsp; <a href="README.ja.md" lang="ja">日本語</a>
</p>

<p align="center">
  <strong>Online library</strong> · 6,711 SVG icons. No sign-in or installation required.<br>
  <strong>SVG Picker Skill</strong> · Ask your AI agent to create PNGs, favicons, React components and logo grids in batches.
</p>

<p align="center">
  <a href="https://svg.quizwink.com/?lang=en"><img src="../.github/readme/library-en.svg" width="132" alt="Open library"></a>
  &nbsp;
  <a href="#install-prompt"><img src="../.github/readme/install-en.svg" width="132" alt="Install skill"></a>
  &nbsp;
  <a href="https://skillhub.cn/skills/@user_38743366/taorobotics-svg-picker"><img src="../.github/readme/skillhub.svg" width="132" alt="View SVG Picker on Tencent SkillHub"></a>
</p>

<p align="center">
  <strong>Live demo</strong> &ensp; <a href="https://svg.quizwink.com/?lang=en"><code>https://svg.quizwink.com/</code></a>
</p>

<p align="center">
  <a href="#sponsors">Sponsors</a> &emsp; <a href="#online-library">Library</a> &emsp; <a href="#installation">Install&nbsp;Skill</a> &emsp; <a href="#prompts">Prompts</a> &emsp; <a href="#command-line">CLI</a> &emsp; <a href="#output-and-troubleshooting">Help</a> &emsp; <a href="#sources-and-licenses">Licenses</a> &emsp; <a href="#contact">WeChat</a> &emsp; <a href="#support">Leave a tip</a>
</p>

<a name="install-prompt"></a>

## <a name="installation" href="#installation"><img src="../.github/readme/headings/en/install-skill.svg" alt="Install SVG Picker Skill"></a>

Send the prompts to an AI assistant that can access GitHub, install skills and run Python. If it can’t install the skill directly, expand the guide for your platform below.

**01　Install the skill**

```text
Install the svg-picker Skill from the link below using the method supported by this AI assistant. Install any required dependencies in an isolated environment and verify that the skill works. If a skill with the same name exists, let me know before overwriting it.
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
```

**02　Try the skill**

```text
Use SVG Picker Skill to find SVG logos for GitHub, Figma and Notion. Bundle them in a ZIP with a list of sources.
```

[More prompts](#prompts)　·　[Website guide](https://svg.quizwink.com/?lang=en#skill)

### Install by platform

These instructions follow the official guides. We haven’t tested every client. Scripts need Python, online downloads need network access, and PNG and ICO exports require the optional dependency below.

<details>
<summary><strong>Codex</strong></summary>

[Standard ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[Official guide](https://developers.openai.com/codex/skills/)

Unzip the standard package and copy the `svg-picker` folder into `~/.agents/skills/`. Try it in a new chat. In Codex CLI or the IDE extension, use `$svg-picker` to select the skill.

On Windows, check that the file is at `%USERPROFILE%\.agents\skills\svg-picker\SKILL.md`.

</details>

<details>
<summary><strong>Claude Code</strong></summary>

[Standard ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[Official guide](https://code.claude.com/docs/en/skills)

Unzip the standard package and place the `svg-picker` folder in `~/.claude/skills/`. Start a session and type `/svg-picker` followed by your task.

</details>

<details>
<summary><strong>Cursor</strong></summary>

[Standard ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[Official guide](https://cursor.com/docs/context/skills)

Unzip the standard package and put the `svg-picker` folder in `.cursor/skills/` in your project. Reopen the project, then select the skill in Agent chat or send the example prompt.

</details>

<details>
<summary><strong>ChatGPT</strong></summary>

[Standard ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[Official guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

If your workspace allows uploads, open Skills, select Add, then Upload from your computer. Follow the prompts to upload the standard package. Python is required, and online searches also need network access.

</details>

<details>
<summary><strong>Google Antigravity</strong></summary>

[Standard ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[Official guide](https://antigravity.google/docs/skills/)

Unzip the standard package and copy the `svg-picker` folder into your project’s `.agents/skills/`. Start a new chat in that project and try the example prompt.

</details>

<details>
<summary><strong>Tencent WorkBuddy</strong></summary>

[Standard ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[Official guide](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

Open SVG Picker in Tencent SkillHub and follow the local installation steps. Alternatively, in WorkBuddy’s Skills panel choose Add skill, then Upload skill. Import the standard package and check that it is enabled.

[SkillHub](https://skillhub.cn/skills/@user_38743366/taorobotics-svg-picker)　·　Alternatively, send this prompt.

```text
Follow https://skillhub.cn/install/skillhub.md to install @user_38743366/taorobotics-svg-picker
```

</details>

<details>
<summary><strong>Doubao Work</strong></summary>

[Doubao ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill-root-v2.2.0.zip)　·　[Official guide](https://docs.volcengine.com/docs/veknow-private/knowledge-compilation-skill-guide?lang=zh)

In the Doubao Work desktop app, open Plugins and Skills, select Add, then Upload skill. Upload the Doubao ZIP without extracting it. Check the list for `svg-picker`.

Both ZIPs contain the same files. The standard package wraps them in a `svg-picker/` folder. The Doubao package places `SKILL.md` and `scripts/` at the [archive root](https://open.doubao.com/document/doubao-developer-guide/skill-integration-guide).

</details>

<details>
<summary><strong>Claude.ai</strong></summary>

[Standard ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[Official guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

Enable code execution and file creation. In Claude’s skills list, choose the upload option, import the standard ZIP and check that SVG Picker is enabled.

</details>

<details>
<summary><strong>Gemini Apps</strong></summary>

[Standard ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[Official guide](https://support.google.com/gemini/answer/18977944?hl=en)

Unzip the standard package and rename `LICENSE` to `LICENSE.txt`. In Skills, select Create, then Upload. Choose the `svg-picker` folder containing `SKILL.md` and confirm. Use local SVG files when scripts can’t access the internet.

</details>

<details>
<summary><strong>Python and optional export dependencies</strong></summary>

Python 3.9+ supports search, downloads, resizing, compression, JSX, SVG grids, and offline previews. PNG, ICO, and PNG grids require Python 3.10+ and [resvg-py](https://pypi.org/project/resvg-py/0.6.0/). You don't need an icon API key, Node.js, a browser extension, or a server.

To enable every export format, run this once inside the installed `svg-picker` folder. Use `python3` or `py -3` if needed. The private `.runtime` directory is specific to your machine.

```sh
python -m pip install --only-binary=:all: --target .runtime -r requirements.txt
```

</details>

Just need an SVG? Search and download from the [online library](https://svg.quizwink.com/?lang=en) without installing anything.

## <a name="sponsors" href="#sponsors"><img src="../.github/readme/headings/en/sponsors.svg" alt="Sponsors"></a>

<table>
  <tr>
    <td align="center" valign="top" width="50%">
      <a href="https://shop.linoroute.com/"><img src="../docs/linoroute-membership.svg" width="520" alt="LinoRoute · AI subscriptions"></a>
      <h3>AI subscriptions</h3>
      Start or renew ChatGPT, Claude, or Gemini plans for use on the official site or app.<br>
      <sub>Unavailable for purchase or use in mainland China.</sub>
    </td>
    <td align="center" valign="top" width="50%">
      <a href="https://linoroute.com/"><img src="../docs/linoroute-gateway.svg" width="520" alt="LinoRoute · AI API gateway"></a>
      <h3>AI API gateway</h3>
      Call GPT, Claude, Gemini, and other models through one API. Pay for what you use.<br>
      <sub>No separate AI subscription required.</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><a href="https://shop.linoroute.com/"><img src="../.github/readme/plans-en.svg" width="132" alt="View plans"></a></td>
    <td align="center"><a href="https://linoroute.com/"><img src="../.github/readme/api-en.svg" width="132" alt="Explore the API"></a></td>
  </tr>
</table>

<p align="center"><sub>The author of SVG Picker operates both LinoRoute services.</sub></p>

## <a name="online-library" href="#online-library"><img src="../.github/readme/headings/en/library.svg" alt="Online library"></a>

Choose English, Japanese, Simplified Chinese, or Traditional Chinese. Press <kbd>/</kbd> to search, select multiple icons, or click a name for a larger preview and its source.

<p align="center">
  <a href="https://svg.quizwink.com/?lang=en&amp;category=brands">Brands&nbsp;<strong>4,499</strong></a> &ensp; <a href="https://svg.quizwink.com/?lang=en&amp;category=cn">China&nbsp;<strong>364</strong></a> &ensp; <a href="https://svg.quizwink.com/?lang=en&amp;category=ai">AI&nbsp;<strong>348</strong></a> &ensp; <a href="https://svg.quizwink.com/?lang=en&amp;category=lucide">UI&nbsp;<strong>2,212</strong></a>
</p>

[![Search, preview, copy, and download icons in SVG Picker](../.github/readme/preview-en.png)](https://svg.quizwink.com/?lang=en)

<details>
<summary><strong>Search, select across pages, and check transparency</strong></summary>

- Try “B站”, “微信支付”, “拼多多”, “飞书”, “工行”, or “Cursor”. Filter by category or source. Counts include separate SVG files for different variants. Chinese brands and AI overlap with other categories.
- Click the copy button on a card to get the SVG code. Downloading one icon gives you an SVG. Multiple icons come in a ZIP with a source manifest and applicable licenses.
- Each page holds up to 48 icons. **Download page** saves the current page. **Download selected** includes icons you picked on other pages. Open **Selected** to review your picks. **Back to library** restores your filters, search, and page.
- Choose the checkerboard to inspect transparent areas. **Auto contrast** affects previews only. Switching themes preserves your chosen background. Icons marked **Outline** or **Silhouette** are community contributions.
- The full library is online. Opening `docs/index.html` directly shows 52 embedded samples. The skill generates a separate `preview.html` for offline browsing of your downloaded icons.

</details>

## <a name="prompts" href="#prompts"><img src="../.github/readme/headings/en/prompts.svg" alt="Prompts"></a>

Pick a task and send its prompt to your agent. For local files, attach the SVG or include its path.

**Download a brand kit**

```text
Use SVG Picker to find SVG logos for GitHub, Figma and Notion.
Bundle them in a ZIP with a list of sources.
```

**Export a transparent PNG**

```text
Use SVG Picker to fit my SVG on a 512×512 transparent canvas.
Center it, preserve its proportions and export a PNG. Keep the original.
```

**Generate a React component**

```text
Use SVG Picker to convert this SVG to a React JSX component.
Support color and size props and include a usage example.
```

**Make a partner logo grid.** Swap in your own list of brands to reuse this layout.

```text
Use SVG Picker Skill to arrange these logos
on white, five per row in this order.
OpenAI, Claude, Gemini, GitHub, Figma,
Google, Apple, Microsoft, Notion, Stripe,
YouTube, Instagram, Spotify,
Discord, simple:Vercel.
Export the grid as SVG and PNG.
Keep individual logos and sources.json.
```

<p align="center">
  <img src="../docs/global-logos.png" width="600" alt="A grid of 15 brand logos generated by SVG Picker in three rows of five">
</p>

**Try another task.** Expand a group to copy a prompt. For ambiguous names, add “List any missing icons and do not substitute other brands.”

<details>
<summary><strong>Find icons</strong> · Articles, checkout screens, variants, wordmarks, and cloud services</summary>

Search brands and cloud services with `thesvg:`, 27 built-in Chinese catalog entries with `cn:`, monochrome logos with `simple:`, and UI icons with `lucide:`. The web library draws on additional Chinese brand collections.

**Article illustrations**

```text
Use SVG Picker Skill to get SVGs for
OpenAI, Claude, Gemini,
Google, Apple, and Microsoft.
Save each file in article-logos and
give me a ZIP
with the source manifest.
```

**Checkout screen**

```text
Use SVG Picker Skill to get 微信支付, 微信小程序,
抖音, TikTok, and Stripe.
Choose the checkmark version of 微信支付
and the horizontal
version of 抖音 with Chinese text.
Keep the SVGs and export 128×128 PNGs
and a preview page.
```

**Compare libraries**

```text
Use SVG Picker Skill to search all
libraries for GitHub and Notion.
Keep one candidate per term per
library, with its source.
Put them on one offline page so I can
pick and download icons.
```

**Brand wordmarks**

```text
Use SVG Picker Skill to list GitHub
variants. Download the wordmark
and default symbol from theSVG as
separate files.
Tell me their filenames, or list
available variants if missing.
```

**Cloud architecture diagrams**

```text
Use SVG Picker Skill to get the AWS Lambda
and Amazon S3 service
icons plus a right arrow from Lucide.
Package the SVGs with their source
manifest.
Do not substitute the Amazon shopping
logo.
```

</details>

<details>
<summary><strong>Export app assets</strong> · Transparent PNGs, favicons, and React components</summary>

**Transparent PNG**

```text
Use SVG Picker Skill to get the original 微信
SVG and a 512×512 PNG.
Preserve its aspect ratio and
transparency.
Give me links to both files.
```

**Website favicon**

```text
Use SVG Picker Skill to convert
public/logo.svg to favicon.ico.
Include 16, 24, 32, 48, 64, 128, and
256 px sizes.
Save it in exports/favicon and keep
the original.
```

**React components**

```text
Use SVG Picker Skill to get search,
settings, and download
icons from Lucide. Make each a 24×24
React JSX component
that accepts props. Save them in
exports/ui and show me
how to import and use one.
```

</details>

<details>
<summary><strong>Batch processing</strong> · Canvas sizes, compression, and logo grids for light and dark themes</summary>

**Match canvas sizes**

```text
Use SVG Picker Skill on every SVG in
assets/logos and its subfolders.
Scale proportionally and center each
on a transparent
128×128 canvas. Export SVGs and PNGs
to exports/logos
and keep the originals.
```

**Compress a directory**

```text
Use SVG Picker Skill to recursively
compress SVGs in assets/icons.
Write copies to exports/min and keep
the originals.
Report the file count, bytes saved,
and any failures.
```

**Light and dark logo grids**

```text
Use SVG Picker Skill to place GitHub,
Apple, and 通义千问 in one row.
Make two versions on #FFFFFF and
#111827. Automatically
select the right icons for each
background.
Save them in light and dark, each with
a preview and PNG.
```

</details>

## <a name="command-line" href="#command-line"><img src="../.github/readme/headings/en/cli.svg" alt="Command line"></a>

Run the examples from the repository root. From the installed skill folder, use `scripts/pick.py` instead.

```sh
python skills/svg-picker/scripts/pick.py "微信" "GitHub" "Figma" --preview
```

| Task | Options |
| --- | --- |
| Search across libraries and preview results | `--search --limit 3 --preview` |
| Keep the original SVG and export a 512×512 PNG | `--png` |
| Favicon / React component | `--ico` / `--react` |
| Resize the canvas / compress a directory | `--size 128` / `--input assets --recursive --compress` |
| Logo grid with five icons per row | `--wall --columns 5 --png` |
| Offline preview / ZIP of all outputs | `--preview` / `--zip` |

Search and conversion take two steps. Choose icons with `--search --preview`, then run again without `--search`, specifying your chosen icons and export options.

<details>
<summary><strong>Preview candidates and choose a source</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "微信" "相机" --search --limit 1 --preview
python skills/svg-picker/scripts/pick.py "GitHub" --list
python skills/svg-picker/scripts/pick.py "GitHub" --variant dark --links
```

By default, `--search` queries four catalogs and returns text results. Add `--preview` to download candidates, and set `--limit` to cap results per term per library. The preview includes only the current batch. Open it offline to filter icons. If clipboard access is blocked, a dialog displays the code for manual copying. The preview exports selected SVGs with source details. Use the script's `--zip` option for all converted files.

Mix libraries in one batch with `cn:`, `thesvg:`, `simple:`, or `lucide:`. Without a prefix, the skill matches known Chinese brands by name and usually fetches other brands from theSVG. If the requested variant is unavailable, it lists alternatives for the same brand.

</details>

<details>
<summary><strong>Chinese brands and background contrast</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "抖音" "微信支付" "微信小程序" "企业微信" "通义千问" --wall --theme dark --preview --png --zip --out dark
python skills/svg-picker/scripts/pick.py "抖音" "即梦" "腾讯混元" "通义千问" --wall --background "#ffffff" --png --out light
python skills/svg-picker/scripts/pick.py "微信支付" "小程序" --library cn --variant outline
python skills/svg-picker/scripts/pick.py "cn:通义千问" "腾讯元宝" "魔搭" --preview
```

The skill's built-in Chinese catalog contains 27 entries with names, variants, and fixed source paths. Use `--library cn --search` with a keyword to search offline. Downloading new icons requires a connection. Douyin (抖音) has a horizontal logo with Chinese text. The 11 TDesign entries, including 微信支付 and 微信小程序, offer `outline`. The 15 Lobe Icons entries, including 即梦, 腾讯混元, and 通义千问, offer `mono`. Automatic light and dark variants for Qwen (通义千问) come from theSVG. Use `cn:通义千问` for color. See the [catalog of names and variants](../skills/svg-picker/scripts/china.py).

| Option | Behavior |
| --- | --- |
| `--theme auto` (default) | Selects a variant for the background. Transparent grids assume a light page. Individual icons keep the library default when no background is specified. |
| `--theme dark` or `--theme light` | Uses a dark navy or white grid background. Add `--background transparent` for a transparent grid. |
| `--background "#182032"` | Sets a six-digit hex color for the grid and selects variants by brightness. Also specifies the intended background for individual icons. |
| `--theme original` | Preserves variants and foreground colors, adds no backplates, and disables smart backgrounds by default in the preview. |

An explicit `--variant` takes precedence. If an automatically chosen variant fails to download, the script tries the same brand's default and records a `warning`. Recolorable TDesign and Lucide icons turn white on dark backgrounds. When contrast is low, the tool adds backplates only to grids and previews. The manifest records the suggested color in `display.backplate`. Toggle “智能衬底” to compare. The checkerboard always shows actual transparent edges. Preview changes leave downloads untouched.

With the optional dependencies installed, resvg-py and Pillow sample visible pixels locally. Otherwise the skill estimates contrast from simple fills. Review gradients, styles, and translucent edges in the preview.

</details>

<details>
<summary><strong>Export several formats at once</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "微信" "simple:GitHub" "lucide:相机" --size 128 --png --react --preview --zip
python skills/svg-picker/scripts/pick.py --input "logo.svg" --ico --png --size 512
python skills/svg-picker/scripts/pick.py --input "assets/logos" --recursive --compress --out "exports/min"
python skills/svg-picker/scripts/pick.py "微信" "GitHub" "Figma" "React" --wall --columns 2 --cell 232x140 --gap 34 --background "#ffffff" --png --zip
```

Repeat `--input` for multiple sources. Directories are one level deep by default. Recursive scans skip the output directory, version control folders, virtual environments, and `node_modules`. The limit is 5 MB per local SVG and 2 MB for a typical remote icon. Output defaults to `svg-icons/`. Use separate `--out` folders for each batch. Different files with the same name get unique filenames. Originals stay intact. Logo grids default to transparent backgrounds. Solid backgrounds inside icons are preserved.

Use `--size 320x180` for a rectangular canvas. Resizing preserves aspect ratio and existing padding. Files without dimensions need a valid `viewBox`. ICO uses seven fixed sizes. SVG grids embed images to isolate styles and render directly in browsers. Keep the individual SVGs for editing.

</details>

<details>
<summary><strong>Use an icon in React</strong></summary>

```jsx
import LucideCameraDefault from "./svg-icons/LucideCameraDefault.jsx";

export function CameraButton() {
  return <button aria-label="拍照"><LucideCameraDefault width={24} height={24} aria-hidden /></button>;
}
```

Icons with IDs use [React 18+ useId](https://react.dev/reference/react/useId) to keep gradient and clipping references unique per component instance. Convert embedded stylesheets to inline styles first. The tool supports static SVGs and excludes dynamic SVGs, external images, and scripts. Review unfamiliar files before importing them, even after the basic checks pass.

</details>

## <a name="output-and-troubleshooting" href="#output-and-troubleshooting"><img src="../.github/readme/headings/en/help.svg" alt="Output and troubleshooting"></a>

- The CLI writes JSON to standard output. Successful entries include `file` and `exports`. Exit code 0 means success, 1 means missing items or failed conversions, and 2 indicates invalid arguments or an overall failure. Successful files remain available even if a variant is missing. If the renderer is missing, install the dependencies above and retry.
- PNGs default to 512×512. Previews, conversions, and ZIPs include a `sources.json` manifest with source URLs, filenames, license notes, and available brand guidelines. The Chinese catalog also writes a separate manifest. Compression may save zero bytes because the tool preserves path coordinate precision.
- Online catalogs are cached for six hours. Use `--refresh` to update immediately. The script requests only public icons and catalogs. Providers can see requested icon paths. Local-only inputs make no network requests.
- Run `python -B -m unittest discover -s tests -v` from the repository root for offline tests. Binary export tests are skipped without the optional renderer.

## <a name="sources-and-licenses" href="#sources-and-licenses"><img src="../.github/readme/headings/en/licenses.svg" alt="Sources and licenses"></a>

The project's own code and documentation use the [MIT license](../LICENSE). Brand assets have separate terms. Click an icon name to check its source or download the full source manifest from the [library footer](https://svg.quizwink.com/?lang=en).

<details>
<summary><strong>Icon libraries, fonts, and attribution</strong></summary>

The web catalog includes [@thesvg/icons 4.1.10](https://www.npmjs.com/package/@thesvg/icons/v/4.1.10), [@lobehub/icons-static-svg 1.107.0](https://www.npmjs.com/package/@lobehub/icons-static-svg/v/1.107.0), and [lucide-static 1.96.0](https://www.npmjs.com/package/lucide-static/v/1.96.0). Additional theSVG entries are limited to icons marked CC0-1.0 in that release. Check brand guidelines before use.

- Color logos added to the Chinese brands category from [SVGLOGO](https://github.com/HeyHuazi/SVGLOGO#版权声明) are for study and reference only. Its MIT license does not cover brand trademarks. Verify permissions before use.
- Outline icons from [Arcticons](https://github.com/Arcticons-Team/Arcticons) use [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Silhouettes from [nullice's NViconsLib](https://github.com/nullice/NViconsLib_Silhouette) use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retain attribution and applicable licenses.
- UnionPay and Tenpay icons come from [Payment Webfont China](https://github.com/orzFly/payment-webfont-cn). Review its trademark notice.
- [Tencent TDesign](https://github.com/Tencent/tdesign-icons) and [Lobe Icons](https://github.com/lobehub/lobe-icons) supply UI and AI brand icons in the Chinese catalog. Retain the corresponding [TDesign](../skills/svg-picker/scripts/LICENSE-tdesign.txt) and [Lobe Icons](../skills/svg-picker/scripts/LICENSE-lobe.txt) licenses.
- The [horizontal Douyin logo](https://lf3-static.bytednsdoc.com/obj/eden-cn/ulkphgeh7nuvspognuhbo/douyin_web/img/images/logo-horizontal.svg) comes directly from the brand's asset server on demand. This project's MIT license excludes brand logos.
- [theSVG](https://github.com/glincker/thesvg) provides brand and cloud service icons and offers an [official skill](https://github.com/glincker/thesvg/tree/main/skills/thesvg). Check its [licensing terms](https://github.com/glincker/thesvg/blob/main/LICENSING.md).
- [Simple Icons](https://github.com/simple-icons/simple-icons) provides monochrome brand icons. See its [brand disclaimer](https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md).
- [Lucide](https://lucide.dev/license) provides UI icons. Keep the bundled [Lucide and Feather licenses](../skills/svg-picker/scripts/LICENSE-lucide.txt) when redistributing these exports.

The website hosts [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc) for Chinese and [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope) for English and numerals. Both use the SIL Open Font License 1.1. See the [Noto Sans SC license](../docs/fonts/OFL-NotoSansSC.txt) and [Manrope license](../docs/fonts/OFL-Manrope.txt).

The [heading generator](../tools/build_headings.py) converts Manrope ExtraBold and [Source Han Sans](https://github.com/adobe-fonts/source-han-sans) Heavy to SVG outlines for the four READMEs.

</details>

<details>
<summary><strong>Rebuild the web catalog</strong></summary>

Install the dependencies in `skills/svg-picker/requirements.txt`. Run `python tools/build_catalog.py` from the repository root to fetch pinned versions, verify archives, and build `docs/catalog/`. See [tools/search.txt](../tools/search.txt) for Chinese aliases and [tools/domestic.txt](../tools/domestic.txt) for additional Chinese sources and search terms. Run `python -m http.server 8000 --directory docs` and open the [local preview](http://localhost:8000/).

After changing interface text or adding Chinese brand names, obtain the font versions listed at the top of the [font build script](../tools/build_fonts.py) and run `python tools/build_fonts.py FONT_DIR` to regenerate the subsets. System fonts supply any missing glyphs.

</details>

## <a name="contact" href="#contact"><img src="../.github/readme/headings/en/contact.svg" alt="WeChat"></a>

Follow the official account for updates. To add me on WeChat, try the main account first and use the backup if needed.

<table>
  <tr>
    <th align="center" width="256">Official</th>
    <th align="center" width="256">Main</th>
    <th align="center" width="256">Backup</th>
  </tr>
  <tr>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat-official.png"><img src="../docs/qrcodes/wechat-official.png" width="172" alt="Official"></a></td>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat.jpg"><img src="../docs/qrcodes/wechat.jpg" width="214" alt="Main"></a></td>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat-backup.jpg"><img src="../docs/qrcodes/wechat-backup.jpg" width="214" alt="Backup"></a></td>
  </tr>
</table>

## <a name="support" href="#support"><img src="../.github/readme/headings/en/support.svg" alt="Leave a tip"></a>

These two codes are for optional tips. Thank you for supporting the project.

<table>
  <tr>
    <th align="center" width="384">WeChat Pay</th>
    <th align="center" width="384">Alipay</th>
  </tr>
  <tr>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat-pay.png"><img src="../docs/qrcodes/wechat-pay.png" width="286" alt="WeChat Pay"></a></td>
    <td align="center" valign="middle"><a href="../docs/qrcodes/alipay.jpg"><img src="../docs/qrcodes/alipay.jpg" width="262" alt="Alipay"></a></td>
  </tr>
</table>

---

<p align="center">
  <a href="https://svg.quizwink.com/?lang=en"><strong>Online library</strong></a> &nbsp;·&nbsp; <a href="#installation">Install the skill</a> &nbsp;·&nbsp; <a href="#prompts">Copy prompts</a> &nbsp;·&nbsp; <a href="https://github.com/taorobotics/svg-picker/releases">Releases</a> &nbsp;·&nbsp; <a href="../LICENSE">MIT</a>
</p>

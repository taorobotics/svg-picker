<p align="center">
  <a href="https://svg.quizwink.com/?lang=zh-TW">
    <img src="../.github/readme/cover.svg" width="1200" alt="SVG Picker · 線上圖示庫與 Agent Skill">
  </a>
</p>

<p align="center">
  <a href="../README.md" lang="zh-Hans">简体中文</a> &nbsp;·&nbsp; <strong>繁體中文</strong> &nbsp;·&nbsp; <a href="README.en.md" lang="en">English</a> &nbsp;·&nbsp; <a href="README.ja.md" lang="ja">日本語</a>
</p>

<p align="center">
  <strong>線上圖示庫</strong>　6,711 個 SVG 圖示，免登入、免安裝。<br>
  <strong>SVG Picker Skill</strong>　讓 AI 助手批次產生 PNG、ICO、React 元件和 Logo 牆。
</p>

<p align="center">
  <a href="https://svg.quizwink.com/?lang=zh-TW"><img src="../.github/readme/library-zh-Hant.svg" width="132" alt="開啟圖示庫"></a>
  &nbsp;
  <a href="#install-prompt"><img src="../.github/readme/install-zh-Hant.svg" width="132" alt="安裝 Skill"></a>
  &nbsp;
  <a href="https://skillhub.cn/skills/@user_38743366/taorobotics-svg-picker"><img src="../.github/readme/skillhub.svg" width="132" alt="在騰訊 SkillHub 查看 SVG Picker"></a>
</p>

<p align="center">
  <strong>線上體驗網址</strong> &ensp; <a href="https://svg.quizwink.com/?lang=zh-TW"><code>https://svg.quizwink.com/</code></a>
</p>

<p align="center">
  <a href="#贊助商">贊&#8288;助&#8288;商</a> &emsp; <a href="#線上圖示庫">圖&#8288;示&#8288;庫</a> &emsp; <a href="#安裝">安&#8288;裝&nbsp;Skill</a> &emsp; <a href="#提示詞">提&#8288;示&#8288;詞</a> &emsp; <a href="#命令列用法">命&#8288;令&#8288;列</a> &emsp; <a href="#輸出結果與疑難排解">疑&#8288;難&#8288;排&#8288;解</a> &emsp; <a href="#來源與授權">授&#8288;權</a> &emsp; <a href="#contact">聯絡與關注</a> &emsp; <a href="#support">打賞支持</a>
</p>

<a name="install-prompt"></a>

## <a name="安裝" href="#安裝"><img src="../.github/readme/headings/zh-Hant/install-skill.svg" alt="安裝 SVG Picker Skill"></a>

請將提示詞傳給能存取 GitHub、安裝 Skill 並執行 Python 的 AI 助理。若無法直接安裝，請展開下方對應平台的教學。

**01　安裝 Skill**

```text
請從以下網址安裝 svg-picker Skill。依目前 AI 助理支援的方式安裝，視需要在獨立環境中安裝相依套件，並確認能否使用。若已有同名 Skill，請先告知我，不要覆寫。
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
```

**02　試用 Skill**

```text
請用 SVG Picker Skill 找出 GitHub、Figma 和 Notion 的 SVG 圖示，附上來源清單並打包成 ZIP。
```

[更多提示詞](#提示詞)　·　[官網安裝指南](https://svg.quizwink.com/?lang=zh-TW#skill)

### 依平台安裝

步驟依各平台官方文件整理，尚未逐一實測。執行指令碼需要 Python，線上取圖需要網路權限。匯出 PNG、ICO 另需安裝下方的選用套件。

<details>
<summary><strong>Codex</strong></summary>

[標準版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文件](https://developers.openai.com/codex/skills/)

解壓縮標準版 ZIP，將 `svg-picker` 資料夾放入 `~/.agents/skills/`。在新對話中試用。Codex CLI 與 IDE 擴充功能也可用 `$svg-picker` 指定技能。

在 Windows 上請確認檔案路徑為 `%USERPROFILE%\.agents\skills\svg-picker\SKILL.md`。

</details>

<details>
<summary><strong>Claude Code</strong></summary>

[標準版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文件](https://code.claude.com/docs/en/skills)

解壓縮標準版 ZIP，將 `svg-picker` 資料夾放入 `~/.claude/skills/`。在新對話中輸入 `/svg-picker` 和任務說明。

</details>

<details>
<summary><strong>Cursor</strong></summary>

[標準版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文件](https://cursor.com/docs/context/skills)

解壓縮標準版 ZIP，將 `svg-picker` 資料夾放入專案的 `.cursor/skills/`。重新開啟專案，在 Agent 對話中選取技能或傳送試用提示詞。

</details>

<details>
<summary><strong>ChatGPT</strong></summary>

[標準版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文件](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

若工作區允許上傳，在 Skills 中點選 Add，再選 Upload from your computer，依提示上傳標準版技能包。需啟用 Python，線上查圖還需要網路權限。

</details>

<details>
<summary><strong>Google Antigravity</strong></summary>

[標準版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文件](https://antigravity.google/docs/skills/)

解壓縮標準版 ZIP，將 `svg-picker` 資料夾放入專案的 `.agents/skills/`。在該專案的新對話中傳送試用提示詞。

</details>

<details>
<summary><strong>騰訊 WorkBuddy</strong></summary>

[標準版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文件](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

在騰訊 SkillHub 開啟 SVG Picker，依提示安裝至本機 Agent。也可在 WorkBuddy 的「技能」中選擇「新增技能」及「上傳技能」，依提示匯入標準版並確認已啟用。

[SkillHub](https://skillhub.cn/skills/@user_38743366/taorobotics-svg-picker)　·　也可以複製這段指令安裝。

```text
請依照 https://skillhub.cn/install/skillhub.md 安裝 @user_38743366/taorobotics-svg-picker。
```

</details>

<details>
<summary><strong>豆包工作</strong></summary>

[豆包版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill-root-v2.2.0.zip)　·　[官方文件](https://docs.volcengine.com/docs/veknow-private/knowledge-compilation-skill-guide?lang=zh)

在豆包工作電腦版開啟「外掛與技能」，選擇「新增」及「上傳技能」。直接上傳豆包版 ZIP，無須解壓縮。完成後在管理頁確認已出現 `svg-picker`。

兩種 ZIP 的內容相同。標準版包含一層 `svg-picker/` 資料夾，豆包版則將 `SKILL.md` 與 `scripts/` 直接放在 [ZIP 根目錄](https://open.doubao.com/document/doubao-developer-guide/skill-integration-guide)。

</details>

<details>
<summary><strong>Claude.ai</strong></summary>

[標準版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文件](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

啟用程式碼執行和檔案建立，在 Claude 的技能清單中選擇上傳，依提示匯入標準版 ZIP，確認 SVG Picker 已啟用。

</details>

<details>
<summary><strong>Gemini Apps</strong></summary>

[標準版 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[官方文件](https://support.google.com/gemini/answer/18977944?hl=en)

解壓縮標準版 ZIP，將 `LICENSE` 改名為 `LICENSE.txt`。在 Skills 中選擇 Create，再點選 Upload，上傳含 `SKILL.md` 的 `svg-picker` 資料夾並確認建立。若指令碼無法連網，請使用本機圖示。

</details>

<details>
<summary><strong>Python 環境與選用匯出套件</strong></summary>

查詢、下載、調整尺寸、壓縮、產生 JSX、SVG 格式的 Logo 牆及離線預覽頁需要 Python 3.9 以上版本。匯出 PNG、ICO 或 PNG 格式的 Logo 牆需要 Python 3.10 以上版本與 [resvg-py](https://pypi.org/project/resvg-py/0.6.0/)。無需圖示服務的 API 金鑰、Node.js、瀏覽器擴充功能或自架伺服器。

若要啟用全部功能，請在安裝後的 `svg-picker` 資料夾內執行一次以下指令。可依環境將 `python` 換成 `python3` 或 `py -3`。專用目錄 `.runtime` 僅供本機使用。

```sh
python -m pip install --only-binary=:all: --target .runtime -r requirements.txt
```

</details>

只想搜尋或下載 SVG？直接開啟[線上圖示庫](https://svg.quizwink.com/?lang=zh-TW)，無須安裝。

## <a name="贊助商" href="#贊助商"><img src="../.github/readme/headings/zh-Hant/sponsors.svg" alt="贊助商"></a>

<table>
  <tr>
    <td align="center" valign="top" width="50%">
      <a href="https://shop.linoroute.com/"><img src="../docs/linoroute-membership.svg" width="520" alt="LinoRoute · AI 會員代儲"></a>
      <h3>AI 會員代儲</h3>
      開通或續訂 ChatGPT、Claude、Gemini 會員<br>在官網或 App 使用<br>
      <sub>目前不支援在中國大陸購買或使用。</sub>
    </td>
    <td align="center" valign="top" width="50%">
      <a href="https://linoroute.com/"><img src="../docs/linoroute-gateway.svg" width="520" alt="LinoRoute · AI API 中繼站"></a>
      <h3>AI API 中繼站</h3>
      用單一 API 呼叫 GPT、Claude、Gemini 等模型<br>依實際用量計費<br>
      <sub>不必另訂各平台的會員方案。</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><a href="https://shop.linoroute.com/"><img src="../.github/readme/plans-zh-Hant.svg" width="132" alt="查看會員方案"></a></td>
    <td align="center"><a href="https://linoroute.com/"><img src="../.github/readme/api-zh-Hant.svg" width="132" alt="查看串接方式"></a></td>
  </tr>
</table>

<p align="center"><sub>兩項 LinoRoute 服務均由 SVG Picker 作者經營。</sub></p>

## <a name="線上圖示庫" href="#線上圖示庫"><img src="../.github/readme/headings/zh-Hant/library.svg" alt="線上圖示庫"></a>

支援繁體中文、簡體中文、英文和日文。按 <kbd>/</kbd> 開始搜尋，點圖示即可複選，點名稱可查看大圖和來源。

<p align="center">
  <a href="https://svg.quizwink.com/?lang=zh-TW&amp;category=brands">品牌&nbsp;<strong>4,499</strong></a> &ensp; <a href="https://svg.quizwink.com/?lang=zh-TW&amp;category=cn">中國品牌&nbsp;<strong>364</strong></a> &ensp; <a href="https://svg.quizwink.com/?lang=zh-TW&amp;category=ai">AI&nbsp;<strong>348</strong></a> &ensp; <a href="https://svg.quizwink.com/?lang=zh-TW&amp;category=lucide">UI&nbsp;<strong>2,212</strong></a>
</p>

[![在 SVG Picker 搜尋、預覽、複製和下載圖示](../.github/readme/preview-zh-TW.png)](https://svg.quizwink.com/?lang=zh-TW)

<details>
<summary><strong>搜尋、跨頁下載與透明背景</strong></summary>

- 試著搜尋「B站」「微信支付」「拼多多」「飞书」「工行」或「Cursor」，也能依類別和來源篩選。數量按 SVG 檔案計算，同一品牌可能有多個版本。中國大陸品牌及 AI 圖示也可能列在其他類別。
- 點卡片上的複製按鈕即可取得程式碼。下載單張會取得 SVG，多張則會打包成 ZIP，內含來源清單和適用的授權文件。
- 每頁最多顯示 48 個圖示。「下載本頁」只下載目前這一頁，「下載所選」會包含跨頁勾選的圖示。點「已選」查看選取項目，點「返回圖示庫」即可回到原本的篩選條件、關鍵字和頁碼。
- 選擇格紋背景可檢查透明區域。「智慧襯底」只影響預覽，切換介面主題時會保留手動設定的底色。標示「線框」或「剪影」的圖示由社群繪製。
- 完整圖示庫需連線使用。直接開啟儲存庫的 `docs/index.html` 只能瀏覽內嵌的 52 個範例。Skill 產生的 `preview.html` 則可離線瀏覽這次下載的圖示。

</details>

## <a name="提示詞" href="#提示詞"><img src="../.github/readme/headings/zh-Hant/prompts.svg" alt="提示詞"></a>

推薦先從以下三個常用範例開始，複製符合需求的提示詞即可。

**打包品牌 Logo**

```text
請用 SVG Picker 找出 GitHub、Figma 和 Notion 的 SVG，
附上來源清單，一起打包成 ZIP。
```

**轉成透明 PNG**

```text
請用 SVG Picker 將我上傳的 SVG 等比例縮放，
放在 512×512 的透明畫布上，匯出 PNG 並保留原檔。
```

**產生 React 元件**

```text
請用 SVG Picker 將我提供的 SVG 轉成 React JSX 元件，
讓我能透過 props 設定顏色和尺寸，並附上使用範例。
```

**試做一張合作夥伴 Logo 牆**　將品牌名稱換成自己的清單即可。

```text
用 SVG Picker Skill 做一張白底 Logo 牆。
依照以下順序，每列 5 個。
OpenAI、Claude、Gemini、GitHub、Figma、
Google、Apple、Microsoft、Notion、Stripe、
YouTube、Instagram、Spotify、
Discord、simple:Vercel。
請提供整張圖的 SVG 和 PNG，
並保留個別圖檔與來源清單。
```

<p align="center">
  <img src="../docs/global-logos.png" width="600" alt="SVG Picker 產生的 15 個品牌 Logo，排成三列五欄">
</p>

**再選一項任務**　展開後即可複製。若品牌名稱容易混淆，可以補上一句「找不到就列出缺少的項目，請勿以其他品牌替代」。

<details>
<summary><strong>尋找圖示</strong> · 文章配圖、付款頁、跨圖庫比對、品牌字標和雲端服務</summary>

Skill 可跨圖庫搜尋。用 `thesvg:` 找品牌和雲端服務，`cn:` 查內建的 27 個中國品牌項目，`simple:` 找單色標誌，`lucide:` 找介面圖示。網頁版的中國品牌分類整合了更多來源。

**文章配圖**

```text
用 SVG Picker Skill 找 OpenAI、Claude、Gemini、
Google、Apple 和 Microsoft 的 SVG。
按品牌分別存到 article-logos，附上來源清單，打包成 ZIP。
```

**付款頁**

```text
用 SVG Picker Skill 找微信支付、微信小程序、抖音、TikTok 和 Stripe。
微信支付選有勾號的版本，抖音選含中文字的橫式標誌。
保留 SVG，另匯出 128×128 PNG 和預覽頁。
```

**跨圖庫比對**

```text
用 SVG Picker Skill 在多個圖庫搜尋 GitHub 和 Notion。
每個圖庫的每個關鍵字最多取一個候選圖示，保留來源。
放在同一個離線預覽頁，讓我挑選並下載。
```

**品牌字標**

```text
用 SVG Picker Skill 列出 GitHub 標誌的版本，分別下載 theSVG
的 wordmark 字標和預設圖形版，並告訴我檔名。
找不到指定版本時，請列出可用版本。
```

**雲端服務架構圖**

```text
用 SVG Picker Skill 取得 AWS Lambda 和 Amazon S3 的服務圖示，
再從 Lucide 找一個向右箭頭，將 SVG 和來源清單一起打包。
請勿用 Amazon 購物網站的 Logo 代替雲端服務圖示。
```

</details>

<details>
<summary><strong>準備開發素材</strong> · 透明 PNG、favicon 和 React 元件</summary>

**透明 PNG**

```text
用 SVG Picker Skill 提供微信的原始 SVG 和一張 512×512 PNG。
保留原始比例及透明區域，並提供兩個檔案連結。
```

**網站 favicon**

```text
用 SVG Picker Skill 將 public/logo.svg 轉成 favicon.ico。
包含 16、24、32、48、64、128、256 像素這七種尺寸。
存到 exports/favicon，保留原圖。
```

**React 元件**

```text
用 SVG Picker Skill 從 Lucide 取得「搜索」「设置」「下载」三個圖示。
統一為 24×24，分別產生可傳入 props 的 React JSX 元件。
存到 exports/ui，附上匯入和使用範例。
```

</details>

<details>
<summary><strong>批次處理</strong> · 統一畫布尺寸、壓縮資料夾內的 SVG 和製作深淺兩套 Logo 牆</summary>

**統一畫布尺寸**

```text
用 SVG Picker Skill 處理 assets/logos 及其子目錄裡的 SVG。
等比例縮放，置中放在 128×128 的透明畫布上。
將 SVG 和 PNG 匯出到 exports/logos，保留原始檔。
```

**批次壓縮**

```text
用 SVG Picker Skill 壓縮 assets/icons 及其子目錄裡的 SVG。
另存到 exports/min，保留原始檔。
列出處理數量、節省的位元組數和處理失敗的檔案。
```

**深淺兩套 Logo 牆**

```text
用 SVG Picker Skill 將 GitHub、Apple、通义千问排成一列。
分別用 #FFFFFF 和 #111827 作為底色，自動選擇適合的版本。
兩套分別存到 light 和 dark，各附預覽頁和 PNG。
```

</details>

## <a name="命令列用法" href="#命令列用法"><img src="../.github/readme/headings/zh-Hant/cli.svg" alt="命令列用法"></a>

以下指令請在儲存庫根目錄執行。若已切換至安裝目錄，請將腳本路徑改為 `scripts/pick.py`。

```sh
python skills/svg-picker/scripts/pick.py "微信" "GitHub" "Figma" --preview
```

| 任務 | 常用參數 |
| --- | --- |
| 跨圖庫搜尋並預覽 | `--search --limit 3 --preview` |
| 保留原始 SVG，另存 512×512 PNG | `--png` |
| 網站圖示 / React 元件 | `--ico` / `--react` |
| 統一畫布尺寸 / 壓縮目錄內的 SVG | `--size 128` / `--input assets --recursive --compress` |
| 每列五個標誌的 Logo 牆 | `--wall --columns 5 --png` |
| 離線預覽 / 打包所有輸出檔 | `--preview` / `--zip` |

搜尋和轉換分兩步完成。先用 `--search --preview` 挑圖，再移除 `--search`，指定圖示和匯出參數。

<details>
<summary><strong>先看圖，再選來源</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "微信" "相机" --search --limit 1 --preview
python skills/svg-picker/scripts/pick.py "GitHub" --list
python skills/svg-picker/scripts/pick.py "GitHub" --variant dark --links
```

`--search` 預設搜尋四個目錄，只傳回文字資訊。加上 `--preview` 會下載候選圖示到本機，`--limit` 則限制每個關鍵字在各圖庫的結果數量。預覽頁只包含這次下載的圖示，可在本機開啟並離線篩選。若瀏覽器限制存取剪貼簿，網頁會顯示可供複製的程式碼。勾選後下載的是 SVG 和對應來源。如需打包所有轉換結果，請使用腳本的 `--zip` 參數。

同一批圖示可用 `cn:`、`thesvg:`、`simple:` 或 `lucide:` 前綴指定不同圖庫。省略前綴時，工具會依名稱比對內建的中國大陸品牌目錄，其他品牌通常從 theSVG 取得。指定來源未提供所需版本時，工具會列出可用版本，不會擅自換成其他品牌。

</details>

<details>
<summary><strong>中國大陸品牌與背景搭配</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "抖音" "微信支付" "微信小程序" "企业微信" "通义千问" --wall --theme dark --preview --png --zip --out dark
python skills/svg-picker/scripts/pick.py "抖音" "即梦" "腾讯混元" "通义千问" --wall --background "#ffffff" --png --out light
python skills/svg-picker/scripts/pick.py "微信支付" "小程序" --library cn --variant outline
python skills/svg-picker/scripts/pick.py "cn:通义千问" "腾讯元宝" "魔搭" --preview
```

Skill 的 `cn:` 目錄收錄 27 個項目，包含名稱、版本和固定的來源路徑。用 `--library cn --search` 加上關鍵字可離線查詢，下載新圖示則需要連線。抖音提供含中文字的橫式標誌。微信支付、微信小程序等 11 項來自 TDesign，可選 `outline`。即梦、腾讯混元、通义千问等 15 項來自 Lobe Icons，可選 `mono`。通义千问的深淺版本由 theSVG 提供，如需彩色版，請指定 `cn:通义千问`。詳見[名稱與版本清單](../skills/svg-picker/scripts/china.py)。

| 用法 | 結果 |
| --- | --- |
| 預設 `--theme auto` | 依底色選擇合適的版本。透明 Logo 牆視為用於淺色頁面。單獨取圖且未指定背景時，保留圖庫的預設版本。 |
| `--theme dark` 或 `--theme light` | 指定目標主題。Logo 牆預設用深藍黑色或白色，如需透明背景可加上 `--background transparent`。 |
| `--background "#182032"` | 指定六位數色碼作為 Logo 牆的底色，依亮度選擇版本。只匯出單張圖示時，也能指定預計使用的底色。 |
| `--theme original` | 保留原始版本和前景色，不加襯底。預覽頁預設關閉智慧襯底。 |

手動指定的 `--variant` 優先。若自動選擇的版本下載失敗，腳本會嘗試下載同品牌的預設版本，並記錄 `warning`。TDesign 和 Lucide 的可變色圖示在深色背景下會顯示為白色。對比不足時，只有 Logo 牆和預覽頁會加上襯底，不會替個別圖檔加底。清單中的 `display.backplate` 是建議的展示底色。預覽時可關閉智慧襯底比較效果，或切換到格紋背景檢查透明邊緣。預覽底色不會寫入下載的檔案。

安裝選用套件後，工具會透過 resvg-py 和 Pillow 在本機取樣可見像素。未安裝時，工具會依簡單的填色資訊估算。遇到複雜漸層、樣式或半透明邊緣，建議預覽確認。

</details>

<details>
<summary><strong>一次匯出多種檔案</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "微信" "simple:GitHub" "lucide:相机" --size 128 --png --react --preview --zip
python skills/svg-picker/scripts/pick.py --input "logo.svg" --ico --png --size 512
python skills/svg-picker/scripts/pick.py --input "assets/logos" --recursive --compress --out "exports/min"
python skills/svg-picker/scripts/pick.py "微信" "GitHub" "Figma" "React" --wall --columns 2 --cell 232x140 --gap 34 --background "#ffffff" --png --zip
```

`--input` 可重複使用。預設只讀取資料夾第一層。遞迴處理時會略過輸出資料夾、版本控制目錄、虛擬環境及 `node_modules`。本機 SVG 上限為 5 MB，一般網路圖示上限為 2 MB。預設輸出至 `svg-icons/`，建議每批用 `--out` 指定不同目錄。若檔名相同但內容不同，工具會自動為新檔案改名，保留原始檔。Logo 牆預設為透明背景，圖示本身的實色底仍會保留。

用 `--size 320x180` 可指定矩形畫布。縮放時會保留原始比例和留白，統一畫布尺寸。未設定尺寸的 SVG 需有有效的 `viewBox`。ICO 包含七種固定解析度。SVG 格式的 Logo 牆以內嵌圖片隔離各圖示的樣式，瀏覽器可直接顯示。如需個別編輯，請保留各圖示的原始檔。

</details>

<details>
<summary><strong>在 React 中使用</strong></summary>

```jsx
import LucideCameraDefault from "./svg-icons/LucideCameraDefault.jsx";

export function CameraButton() {
  return <button aria-label="拍照"><LucideCameraDefault width={24} height={24} aria-hidden /></button>;
}
```

含有 ID 的圖示會使用 [React 18 以上版本的 useId](https://react.dev/reference/react/useId)，讓各元件實例的漸層和裁切參照彼此獨立。內嵌樣式表需先轉成行內樣式。工具不支援動態 SVG、外部圖片連結或指令碼。工具只對靜態檔案做基本檢查，匯入來源不明的檔案時仍應先檢查內容。

</details>

## <a name="輸出結果與疑難排解" href="#輸出結果與疑難排解"><img src="../.github/readme/headings/zh-Hant/help.svg" alt="輸出結果與疑難排解"></a>

- 標準輸出採 JSON 格式。成功的項目會有 `file` 和 `exports` 欄位。結束代碼 0 代表成功，1 代表部分項目缺漏或轉換失敗，2 代表參數錯誤或整體執行失敗。即使缺少某個版本，其他成功的項目仍會輸出。若缺少算繪套件，請依前述步驟安裝後重新匯出。
- PNG 預設為 512×512 像素。預覽、轉換或打包時會保留 `sources.json`，記錄來源、檔名、授權提示及可查閱的品牌規範。ZIP 內含清單，使用 `cn:` 目錄的圖示時也會另存一份。壓縮不會捨去路徑座標的精度，有時檔案大小會維持不變。
- 線上目錄會快取六小時，可用 `--refresh` 立即更新。腳本只會請求公開圖示和目錄，網路服務提供者能看見圖示路徑。僅處理本機檔案時不會連網。
- 在儲存庫根目錄執行 `python -B -m unittest discover -s tests -v` 即可進行離線測試。若未安裝選用的算繪套件，會略過二進位格式測試。

## <a name="來源與授權" href="#來源與授權"><img src="../.github/readme/headings/zh-Hant/licenses.svg" alt="來源與授權"></a>

本專案的原創程式碼與說明文件採用 [MIT 授權](../LICENSE)。各品牌的標誌與素材另有使用規範。點圖示名稱可查看出處，也可以到[圖示庫](https://svg.quizwink.com/?lang=zh-TW)頁尾下載來源清單。

<details>
<summary><strong>圖庫、字型與授權說明</strong></summary>

網頁版的擴充圖示來自 [@thesvg/icons 4.1.10](https://www.npmjs.com/package/@thesvg/icons/v/4.1.10)、[@lobehub/icons-static-svg 1.107.0](https://www.npmjs.com/package/@lobehub/icons-static-svg/v/1.107.0) 和 [lucide-static 1.96.0](https://www.npmjs.com/package/lucide-static/v/1.96.0)。新增的 theSVG 項目僅採用該版本標示為 CC0-1.0 的圖示。使用前仍須核對品牌規範。

- 線上圖示庫「中國大陸品牌」分類新增的彩色標誌來自 [SVGLOGO](https://github.com/HeyHuazi/SVGLOGO#版权声明)，僅供學習與參考。該專案的 MIT 授權不涵蓋各品牌的商標權，使用前請確認授權範圍。
- 線框圖示來自 [Arcticons](https://github.com/Arcticons-Team/Arcticons)，採用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。剪影圖示來自 [nullice 的 NViconsLib](https://github.com/nullice/NViconsLib_Silhouette)，採用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。請保留署名及適用的授權資訊。
- 銀聯和財付通圖示來自 [Payment Webfont China](https://github.com/orzFly/payment-webfont-cn)，請留意該專案的商標聲明。
- [騰訊 TDesign](https://github.com/Tencent/tdesign-icons) 和 [Lobe Icons](https://github.com/lobehub/lobe-icons) 提供 `cn:` 目錄中的介面和 AI 品牌圖示。下載這些圖示時請保留對應的 [TDesign 授權文件](../skills/svg-picker/scripts/LICENSE-tdesign.txt) 和 [Lobe Icons 授權文件](../skills/svg-picker/scripts/LICENSE-lobe.txt)。
- [抖音橫式標誌](https://lf3-static.bytednsdoc.com/obj/eden-cn/ulkphgeh7nuvspognuhbo/douyin_web/img/images/logo-horizontal.svg) 在需要時從品牌網站的靜態資源服務載入。品牌標誌不適用本專案的 MIT 授權。
- [theSVG](https://github.com/glincker/thesvg) 提供品牌和雲端服務目錄，也有自己的[官方 Skill](https://github.com/glincker/thesvg/tree/main/skills/thesvg)。請核對[各項授權](https://github.com/glincker/thesvg/blob/main/LICENSING.md)。
- [Simple Icons](https://github.com/simple-icons/simple-icons) 提供單色品牌圖示，請參閱[品牌聲明](https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md)。
- [Lucide](https://lucide.dev/license) 提供介面圖示。工具會隨對應的匯出檔附上 [Lucide 和 Feather 授權文件](../skills/svg-picker/scripts/LICENSE-lucide.txt)，再次散布時請一併保留。

網頁中文使用 [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc)，英文和數字使用 [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope)。兩款字型均由本站託管，採用 SIL Open Font License 1.1，隨附 [Noto Sans SC 授權文件](../docs/fonts/OFL-NotoSansSC.txt) 和 [Manrope 授權文件](../docs/fonts/OFL-Manrope.txt)。

本頁的章節標題採用[思源黑體](https://github.com/adobe-fonts/source-han-sans) Heavy 和 Manrope ExtraBold，由[標題產生腳本](../tools/build_headings.py)將字形轉為 SVG 路徑。

</details>

<details>
<summary><strong>維護者如何重建線上圖示庫</strong></summary>

安裝 `skills/svg-picker/requirements.txt` 所列的套件，在儲存庫根目錄執行 `python tools/build_catalog.py`。腳本會下載指定版本、驗證封存檔並產生 `docs/catalog/`。常用中文別名見 [tools/search.txt](../tools/search.txt)，新增的中國大陸品牌圖示來源與搜尋詞見 [tools/domestic.txt](../tools/domestic.txt)。執行 `python -m http.server 8000 --directory docs` 後開啟[本機預覽](http://localhost:8000/)。

更新介面文字或新增中文品牌後，可依[字型建置腳本](../tools/build_fonts.py)開頭的版本說明準備字型，執行 `python tools/build_fonts.py FONT_DIR` 重新產生網頁字型子集。若有缺字，瀏覽器會以系統字型補上。

</details>

## <a name="contact" href="#contact"><img src="../.github/readme/headings/zh-Hant/contact.svg" alt="聯絡與關注"></a>

關注公眾號以取得專案更新。請優先加入主微信，無法加入時再用備用微信。

<table>
  <tr>
    <th align="center" width="256">公眾號</th>
    <th align="center" width="256">主微信</th>
    <th align="center" width="256">備用微信</th>
  </tr>
  <tr>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat-official.png"><img src="../docs/qrcodes/wechat-official.png" width="172" alt="公眾號"></a></td>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat.jpg"><img src="../docs/qrcodes/wechat.jpg" width="214" alt="主微信"></a></td>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat-backup.jpg"><img src="../docs/qrcodes/wechat-backup.jpg" width="214" alt="備用微信"></a></td>
  </tr>
</table>

## <a name="support" href="#support"><img src="../.github/readme/headings/zh-Hant/support.svg" alt="打賞支持"></a>

以下兩個 QR 碼僅供自願打賞。謝謝你的支持。

<table>
  <tr>
    <th align="center" width="384">微信打賞</th>
    <th align="center" width="384">支付寶打賞</th>
  </tr>
  <tr>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat-pay.png"><img src="../docs/qrcodes/wechat-pay.png" width="286" alt="微信打賞"></a></td>
    <td align="center" valign="middle"><a href="../docs/qrcodes/alipay.jpg"><img src="../docs/qrcodes/alipay.jpg" width="262" alt="支付寶打賞"></a></td>
  </tr>
</table>

---

<p align="center">
  <a href="https://svg.quizwink.com/?lang=zh-TW"><strong>線上圖示庫</strong></a> &nbsp;·&nbsp; <a href="#安裝">安裝 Skill</a> &nbsp;·&nbsp; <a href="#提示詞">複製提示詞</a> &nbsp;·&nbsp; <a href="https://github.com/taorobotics/svg-picker/releases">版本紀錄</a> &nbsp;·&nbsp; <a href="../LICENSE">MIT</a>
</p>

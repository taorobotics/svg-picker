<p align="center">
  <a href="https://svg.quizwink.com/?lang=ja">
    <img src="../.github/readme/cover.svg" width="1200" alt="SVG Picker · オンラインアイコンライブラリと Agent Skill">
  </a>
</p>

<p align="center">
  <a href="../README.md" lang="zh-Hans">简体中文</a> &nbsp;·&nbsp; <a href="README.zh-Hant.md" lang="zh-Hant">繁體中文</a> &nbsp;·&nbsp; <a href="README.en.md" lang="en">English</a> &nbsp;·&nbsp; <strong>日本語</strong>
</p>

<p align="center">
  <strong>オンラインライブラリ</strong>　6,711 点の SVG をログイン・インストール不要で利用できます。<br>
  <strong>SVG Picker Skill</strong>　AI で PNG、ファビコン、React コンポーネント、ロゴ一覧を一括作成。
</p>

<p align="center">
  <a href="https://svg.quizwink.com/?lang=ja"><img src="../.github/readme/library-ja.svg" width="132" alt="ライブラリ"></a>
  &nbsp;
  <a href="#install-prompt"><img src="../.github/readme/install-ja.svg" width="132" alt="Skill を導入"></a>
  &nbsp;
  <a href="https://skillhub.cn/skills/@user_38743366/taorobotics-svg-picker"><img src="../.github/readme/skillhub.svg" width="132" alt="Tencent SkillHub で SVG Picker を開く"></a>
</p>

<p align="center">
  <strong>オンライン体験</strong> &ensp; <a href="https://svg.quizwink.com/?lang=ja"><code>https://svg.quizwink.com/</code></a>
</p>

<p align="center">
  <a href="#スポンサー">ス&#8288;ポ&#8288;ン&#8288;サ&#8288;ー</a> &emsp; <a href="#オンラインライブラリ">ラ&#8288;イ&#8288;ブ&#8288;ラ&#8288;リ</a> &emsp; <a href="#インストール">Skill&nbsp;の&#8288;導&#8288;入</a> &emsp; <a href="#プロンプト集">プ&#8288;ロ&#8288;ン&#8288;プ&#8288;ト</a> &emsp; <a href="#コマンドライン">CLI</a> &emsp; <a href="#出力とトラブルシューティング">ヘ&#8288;ル&#8288;プ</a> &emsp; <a href="#出典とライセンス">ラ&#8288;イ&#8288;セ&#8288;ン&#8288;ス</a> &emsp; <a href="#contact">WeChat</a> &emsp; <a href="#support">開発を応援</a>
</p>

<a name="install-prompt"></a>

## <a name="インストール" href="#インストール"><img src="../.github/readme/headings/ja/install-skill.svg" alt="SVG Picker Skill の導入"></a>

GitHub にアクセスでき、スキルの導入と Python の実行が可能な AI アシスタントに送ってください。直接導入できない場合は、下の各環境の手順をご覧ください。

**01　Skill をインストール**

```text
以下のリンクから svg-picker Skill を、この AI アシスタントに対応した方法でインストールしてください。必要な依存パッケージは専用の環境にインストールし、動作を確認してください。同名のスキルがある場合は上書きせず、先に知らせてください。
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
```

**02　Skill を試す**

```text
SVG Picker Skill で GitHub、Figma、Notion の SVG ロゴを探し、出典一覧と一緒に ZIP にまとめてください。
```

[その他のプロンプト](#プロンプト集)　·　[公式サイトのガイド](https://svg.quizwink.com/?lang=ja#skill)

### 環境別のインストール手順

手順は各社の公式ドキュメントに基づいています。各クライアントでの実機検証は完了していません。スクリプトの実行には Python、オンラインでの取得にはネットワーク接続、PNG・ICO の出力には下記の追加パッケージが必要です。

<details>
<summary><strong>Codex</strong></summary>

[標準 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[公式ガイド](https://developers.openai.com/codex/skills/)

標準 ZIP を展開し、`svg-picker` フォルダを `~/.agents/skills/` に置きます。新しいチャットで試してください。Codex CLI と IDE 拡張機能では `$svg-picker` で指定できます。

Windows では次の場所にファイルがあることを確認してください。`%USERPROFILE%\.agents\skills\svg-picker\SKILL.md`

</details>

<details>
<summary><strong>Claude Code</strong></summary>

[標準 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[公式ガイド](https://code.claude.com/docs/en/skills)

標準 ZIP を展開し、`svg-picker` フォルダを `~/.claude/skills/` に置きます。新しいセッションで `/svg-picker` に続けて依頼内容を入力します。

</details>

<details>
<summary><strong>Cursor</strong></summary>

[標準 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[公式ガイド](https://cursor.com/docs/context/skills)

標準 ZIP を展開し、`svg-picker` フォルダをプロジェクトの `.cursor/skills/` に置きます。プロジェクトを開き直し、Agent のチャットでスキルを選ぶか、サンプルを送信してください。

</details>

<details>
<summary><strong>ChatGPT</strong></summary>

[標準 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[公式ガイド](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

アップロードが許可されたワークスペースで Skills を開き、Add、Upload from your computer の順に選び、案内に従って標準版をアップロードします。Python が必要です。オンライン検索にはネットワーク接続も必要です。

</details>

<details>
<summary><strong>Google Antigravity</strong></summary>

[標準 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[公式ガイド](https://antigravity.google/docs/skills/)

標準 ZIP を展開し、`svg-picker` フォルダをプロジェクトの `.agents/skills/` に置きます。そのプロジェクトの新しいチャットでサンプルを試してください。

</details>

<details>
<summary><strong>Tencent WorkBuddy</strong></summary>

[標準 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[公式ガイド](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

Tencent SkillHub で SVG Picker を開き、案内に従ってローカルに導入します。WorkBuddy の「技能」で「添加技能」「上传技能」を選び、標準版を読み込んで有効化することもできます。

[SkillHub](https://skillhub.cn/skills/@user_38743366/taorobotics-svg-picker)　·　以下のプロンプトでも導入できます。

```text
https://skillhub.cn/install/skillhub.md に従って @user_38743366/taorobotics-svg-picker をインストールしてください。
```

</details>

<details>
<summary><strong>豆包工作</strong></summary>

[豆包用 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill-root-v2.2.0.zip)　·　[公式ガイド](https://docs.volcengine.com/docs/veknow-private/knowledge-compilation-skill-guide?lang=zh)

豆包工作のデスクトップ版で「插件·技能」を開き、「添加」「上传技能」を選びます。豆包用 ZIP を展開せずにアップロードし、管理画面で `svg-picker` を確認します。

どちらの ZIP にも同じファイルが入っています。標準版は `svg-picker/` フォルダにまとめてあり、豆包版は `SKILL.md` と `scripts/` を [ZIP のルート](https://open.doubao.com/document/doubao-developer-guide/skill-integration-guide)に配置しています。

</details>

<details>
<summary><strong>Claude.ai</strong></summary>

[標準 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[公式ガイド](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

コードの実行とファイル作成を有効にします。Claude のスキル一覧でアップロードを選び、標準 ZIP を読み込んで SVG Picker が有効か確認します。

</details>

<details>
<summary><strong>Gemini Apps</strong></summary>

[標準 ZIP](https://github.com/taorobotics/svg-picker/releases/download/v2.2.0/svg-picker-skill.zip)　·　[公式ガイド](https://support.google.com/gemini/answer/18977944?hl=en)

標準 ZIP を展開し、`LICENSE` を `LICENSE.txt` に変更します。Skills で Create、Upload を選び、`SKILL.md` がある `svg-picker` フォルダをアップロードして作成します。ネットワークを使えない環境では手元の SVG をご利用ください。

</details>

<details>
<summary><strong>Python 環境と追加の依存パッケージ</strong></summary>

検索、ダウンロード、サイズ変更、圧縮、JSX・SVG ロゴ一覧の生成、オフラインプレビューには Python 3.9 以上が必要です。PNG、ICO、PNG 形式のロゴ一覧には Python 3.10 以上と [resvg-py](https://pypi.org/project/resvg-py/0.6.0/) が必要です。アイコン用 API キー、Node.js、ブラウザ拡張、自前のサーバーは不要です。

すべての機能を有効にするには、インストール先の `svg-picker` フォルダで次のコマンドを 1 回実行します。環境に応じて `python` を `python3` または `py -3` に置き換えてください。`.runtime` はそのマシン専用です。

```sh
python -m pip install --only-binary=:all: --target .runtime -r requirements.txt
```

</details>

SVG の検索とダウンロードだけなら[オンラインライブラリ](https://svg.quizwink.com/?lang=ja)をインストールなしで使えます。

## <a name="スポンサー" href="#スポンサー"><img src="../.github/readme/headings/ja/sponsors.svg" alt="スポンサー"></a>

<table>
  <tr>
    <td align="center" valign="top" width="50%">
      <a href="https://shop.linoroute.com/"><img src="../docs/linoroute-membership.svg" width="520" alt="LinoRoute · AI プラン決済"></a>
      <h3>AI プラン決済</h3>
      ChatGPT、Claude、Gemini の契約・更新を代行。公式サイトやアプリで使えます。<br>
      <sub>現在、中国本土では購入・利用できません。</sub>
    </td>
    <td align="center" valign="top" width="50%">
      <a href="https://linoroute.com/"><img src="../docs/linoroute-gateway.svg" width="520" alt="LinoRoute · AI API 連携"></a>
      <h3>AI API 連携</h3>
      1 つの API で GPT、Claude、Gemini などを利用できます。料金は使った分だけです。<br>
      <sub>各サービスの有料プランへの加入は不要です。</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><a href="https://shop.linoroute.com/"><img src="../.github/readme/plans-ja.svg" width="132" alt="プランを見る"></a></td>
    <td align="center"><a href="https://linoroute.com/"><img src="../.github/readme/api-ja.svg" width="132" alt="接続方法を見る"></a></td>
  </tr>
</table>

<p align="center"><sub>両サービスとも SVG Picker の作者が運営しています。</sub></p>

## <a name="オンラインライブラリ" href="#オンラインライブラリ"><img src="../.github/readme/headings/ja/library.svg" alt="オンラインライブラリ"></a>

ログインは不要です。日本語、英語、中国語（簡体字・繁体字）に対応しています。<kbd>/</kbd> で検索を開始し、アイコンをクリックして複数選択できます。名前をクリックすると拡大表示と出典を確認できます。

<p align="center">
  <a href="https://svg.quizwink.com/?lang=ja&amp;category=brands">ブランド&nbsp;<strong>4,499</strong></a> &ensp; <a href="https://svg.quizwink.com/?lang=ja&amp;category=cn">中国&nbsp;<strong>364</strong></a> &ensp; <a href="https://svg.quizwink.com/?lang=ja&amp;category=ai">AI&nbsp;<strong>348</strong></a> &ensp; <a href="https://svg.quizwink.com/?lang=ja&amp;category=lucide">UI&nbsp;<strong>2,212</strong></a>
</p>

[![SVG Picker でアイコンを検索、プレビュー、コピー、ダウンロードする画面](../.github/readme/preview-ja.png)](https://svg.quizwink.com/?lang=ja)

<details>
<summary><strong>検索、複数ページからの一括ダウンロード、透過の確認</strong></summary>

- 「B站」「微信支付」「拼多多」「飞书」「工行」「Cursor」などで検索し、カテゴリや提供元で絞り込めます。件数は SVG ファイル単位です。1 ブランドに複数のバリエーションがあり、中国ブランドや AI は他のカテゴリと重複します。
- カードのコピーボタンで SVG コードを取得できます。1 点なら SVG、複数なら出典一覧と該当するライセンスファイルを含む ZIP をダウンロードできます。
- 1 ページに最大 48 点を表示します。「ページを保存」は現在のページのみ、「選択分を保存」はページをまたいで選んだアイコンが対象です。「選択中」で選択内容を確認し、「一覧に戻る」で元の検索条件とページに戻れます。
- 市松模様の背景で透過部分を確認できます。「背景の自動調整」はプレビュー専用です。テーマを切り替えても、手動で選んだ背景色は維持されます。「アウトライン」と「シルエット」はコミュニティが制作したアイコンです。
- 全件の検索にはオンライン版をご利用ください。リポジトリ内の `docs/index.html` を直接開くと、内蔵のサンプル 52 点を表示します。Skill が生成した `preview.html` では、今回ダウンロードしたアイコンをオフラインで閲覧できます。

</details>

## <a name="プロンプト集" href="#プロンプト集"><img src="../.github/readme/headings/ja/prompts.svg" alt="プロンプト集"></a>

まずは次の 3 つから、目的に合うプロンプトをコピーしてお試しください。

**ブランドロゴを ZIP にまとめる**

```text
SVG Picker で GitHub、Figma、Notion の SVG を探し、
出典一覧と一緒に ZIP にまとめてください。
```

**透過 PNG に変換する**

```text
SVG Picker でアップロードした SVG の縦横比を保ち、
512×512 の透明なキャンバスに収めて PNG で出力してください。
元の SVG も残してください。
```

**React コンポーネントを作る**

```text
SVG Picker で添付の SVG を React JSX コンポーネントに変換してください。
色とサイズを props で指定できるようにして、使用例も示してください。
```

**パートナー企業のロゴ一覧を作る**　ブランド名を入れ替えると同じレイアウトを再利用できます。

```text
SVG Picker Skill でロゴを白い背景に
次の順で 1 行 5 点ずつ並べてください。
OpenAI、Claude、Gemini、GitHub、Figma、
Google、Apple、Microsoft、Notion、Stripe、
YouTube、Instagram、Spotify、
Discord、simple:Vercel。
一覧を SVG と PNG で出力し、
個別のロゴと出典一覧も残してください。
```

<p align="center">
  <img src="../docs/global-logos.png" width="600" alt="SVG Picker で 15 ブランドのロゴを 3 行 5 列に並べた例">
</p>

**ほかの用途を試す**　下の項目を開いてコピーできます。似た名前のブランドがあるときは「見つからないものは一覧にして、別のブランドで代用しないでください」と添えてください。

<details>
<summary><strong>アイコンを探す</strong> · 記事、決済画面、複数ライブラリの比較、ワードマーク、クラウドサービス</summary>

Skill では、ブランドやクラウドサービスは `thesvg:`、内蔵の中国ブランド 27 件は `cn:`、単色ロゴは `simple:`、UI アイコンは `lucide:` で検索できます。Web 版の中国ブランドにはほかのライブラリのアイコンも含まれます。

**記事に使うロゴ**

```text
SVG Picker Skill で OpenAI、Claude、Gemini、
Google、Apple、Microsoft の SVG を探してください。
各ファイルを article-logos に保存し、出典一覧と一緒に ZIP にしてください。
```

**決済画面**

```text
SVG Picker Skill で 微信支付、微信小程序、抖音、TikTok、Stripe を探してください。
微信支付 はチェックマーク付き、抖音 は中国語表記のある横長版を選んでください。
SVG を残して、128×128 PNG とプレビュー用のページも作ってください。
```

**複数のライブラリで比較**

```text
SVG Picker Skill で GitHub と Notion を複数のライブラリから検索してください。
各ライブラリから検索語ごとに 1 点まで選び、出典も残してください。
オフラインで候補を選んでダウンロードできるページにまとめてください。
```

**ブランドのワードマーク**

```text
SVG Picker Skill で GitHub のバリエーションを一覧にして、theSVG の
wordmark とデフォルトの図形ロゴを別々にダウンロードしてください。
ファイル名を教えてください。指定した版がなければ候補を挙げてください。
```

**クラウド構成図**

```text
SVG Picker Skill で AWS Lambda と Amazon S3 のサービスアイコンを取得し、
Lucide の右矢印を加え、SVG と出典一覧をまとめてください。
Amazon の通販サイトのロゴで代用しないでください。
```

</details>

<details>
<summary><strong>開発用の素材を作る</strong> · 透過 PNG、ファビコン、React コンポーネント</summary>

**透過 PNG**

```text
SVG Picker Skill で 微信 の元の SVG と 512×512 PNG を用意してください。
縦横比と透過部分を維持し、両方のファイルへのリンクをください。
```

**ファビコン**

```text
SVG Picker Skill で public/logo.svg を favicon.ico に変換してください。
16、24、32、48、64、128、256 ピクセルの 7 サイズを含めてください。
元のファイルを残して exports/favicon に保存してください。
```

**React コンポーネント**

```text
SVG Picker Skill で Lucide から検索、設定、ダウンロードのアイコンを取得してください。
24×24 に統一し、props を渡せる React JSX コンポーネントを 1 点ずつ作ってください。
exports/ui に保存し、インポートして使う例も付けてください。
```

</details>

<details>
<summary><strong>一括処理</strong> · キャンバスの統一、フォルダ内の圧縮、明暗 2 種類のロゴ一覧</summary>

**キャンバスの統一**

```text
SVG Picker Skill で assets/logos 以下の全 SVG を処理してください。
縦横比を保って拡大縮小し、128×128 の透明なキャンバスの中央に配置してください。
元のファイルを残して、SVG と PNG を exports/logos に出力してください。
```

**一括圧縮**

```text
SVG Picker Skill で assets/icons 以下の全 SVG を圧縮してください。
元のファイルを残して exports/min に保存してください。
処理件数、削減したバイト数、失敗したファイルの一覧を教えてください。
```

**明暗 2 種類のロゴ一覧**

```text
SVG Picker Skill で GitHub、Apple、通义千问 を 1 行に並べてください。
背景色は #FFFFFF と #111827 の 2 種類で、各背景に合う版を自動で選んでください。
light と dark に分けて保存し、それぞれにプレビューと PNG を付けてください。
```

</details>

## <a name="コマンドライン" href="#コマンドライン"><img src="../.github/readme/headings/ja/cli.svg" alt="コマンドライン"></a>

リポジトリのルートで実行します。Skill のインストール先に移動した場合は、スクリプトのパスを `scripts/pick.py` に変更してください。

```sh
python skills/svg-picker/scripts/pick.py "微信" "GitHub" "Figma" --preview
```

| 用途 | 主なオプション |
| --- | --- |
| 複数のライブラリを検索してプレビュー | `--search --limit 3 --preview` |
| 元の SVG を残して 512×512 PNG を保存 | `--png` |
| ファビコン / React コンポーネント | `--ico` / `--react` |
| キャンバスを統一 / フォルダ内の SVG を圧縮 | `--size 128` / `--input assets --recursive --compress` |
| 1 行 5 点のロゴ一覧 | `--wall --columns 5 --png` |
| オフラインプレビュー / 出力をまとめて ZIP に保存 | `--preview` / `--zip` |

検索と変換は 2 段階で行います。まず `--search --preview` でアイコンを選び、次に `--search` を外してアイコン名と出力オプションを指定します。

<details>
<summary><strong>候補を見比べて提供元を選ぶ</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "微信" "相机" --search --limit 1 --preview
python skills/svg-picker/scripts/pick.py "GitHub" --list
python skills/svg-picker/scripts/pick.py "GitHub" --variant dark --links
```

`--search` は既定で 4 つのカタログを検索し、テキストで結果を返します。`--preview` を追加すると、候補をローカルにダウンロードします。`--limit` は検索語ごと、カタログごとの上限です。プレビューには今回取得した項目だけが表示され、オフラインで絞り込めます。ブラウザがクリップボードへの書き込みを制限している場合は、手動コピー用のコードが表示されます。プレビューで選択して保存できるのは SVG と出典です。変換結果をすべて取得するには、スクリプトで `--zip` を指定してください。

`cn:`、`thesvg:`、`simple:`、`lucide:` の接頭辞を付けると、1 回の処理で複数のライブラリを使えます。省略すると、内蔵の中国ブランドは名前で照合し、それ以外のブランドは通常 theSVG から取得します。指定した提供元に目的のバリエーションがない場合は、ブランドを変えずに選択肢を返します。

</details>

<details>
<summary><strong>中国ブランドと背景に合わせた表示</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "抖音" "微信支付" "微信小程序" "企业微信" "通义千问" --wall --theme dark --preview --png --zip --out dark
python skills/svg-picker/scripts/pick.py "抖音" "即梦" "腾讯混元" "通义千问" --wall --background "#ffffff" --png --out light
python skills/svg-picker/scripts/pick.py "微信支付" "小程序" --library cn --variant outline
python skills/svg-picker/scripts/pick.py "cn:通义千问" "腾讯元宝" "魔搭" --preview
```

Skill の中国ブランドカタログには 27 点の名称、バリエーション、取得先の固定パスが登録されています。`--library cn --search` と検索語を指定すればオフラインで検索できます。新しいアイコンのダウンロードにはネット接続が必要です。抖音 は中国語表記のある横長版です。微信支付、微信小程序 など TDesign の 11 点には `outline`、即梦、腾讯混元、通义千问 など Lobe Icons の 15 点には `mono` を指定できます。通义千问 の明暗自動選択には theSVG を使います。カラー版には `cn:通义千问` を指定してください。詳しくは[名称とバリエーションの一覧](../skills/svg-picker/scripts/china.py)をご覧ください。

| 指定方法 | 動作 |
| --- | --- |
| 既定の `--theme auto` | 実際の背景色に合わせて選択。透過のロゴ一覧は明るいページを想定します。単体で背景指定がない場合は提供元の既定版を使います。 |
| `--theme dark` または `--theme light` | ロゴ一覧の背景を濃紺または白にします。透過させるには `--background transparent` を追加します。 |
| `--background "#182032"` | 6 桁のカラーコードを背景に使い、明るさに合わせて選択。単体でも使用先の背景を指定できます。 |
| `--theme original` | バリエーション、前景色、アイコンの下地を自動調整しません。プレビューでも下地の自動調整は既定でオフです。 |

明示した `--variant` が優先されます。自動選択した版の取得に失敗すると、同じブランドの既定版を試し、`warning` を記録します。背景が暗いときは、TDesign と Lucide の色を変更できるアイコンを白にします。コントラストが不足する場合に下地を加えるのはロゴ一覧とプレビューだけです。単体のアイコンには下地を加えません。出典一覧の `display.backplate` は表示用の推奨色です。オフラインのプレビューでは背景の自動調整をオフにして比較できます。市松模様の背景は常に実際の透過部分を示します。背景の変更はダウンロードファイルに影響しません。

依存パッケージを導入すると、resvg-py と Pillow で可視ピクセルをローカルでサンプリングします。未導入の場合は単純な塗りの色から推定するため、複雑なグラデーションやスタイル、半透明の縁はプレビューで確認してください。

</details>

<details>
<summary><strong>複数の形式にまとめて書き出す</strong></summary>

```sh
python skills/svg-picker/scripts/pick.py "微信" "simple:GitHub" "lucide:相机" --size 128 --png --react --preview --zip
python skills/svg-picker/scripts/pick.py --input "logo.svg" --ico --png --size 512
python skills/svg-picker/scripts/pick.py --input "assets/logos" --recursive --compress --out "exports/min"
python skills/svg-picker/scripts/pick.py "微信" "GitHub" "Figma" "React" --wall --columns 2 --cell 232x140 --gap 34 --background "#ffffff" --png --zip
```

`--input` は複数回指定できます。通常はフォルダ直下だけを読み込みます。再帰処理では、出力先、バージョン管理用ディレクトリ、仮想環境、node_modules を除外します。上限はローカル SVG が 5 MB、通常のネット上のアイコンが 2 MB です。既定の出力先は `svg-icons/` です。処理ごとに `--out` で別の保存先を指定すると整理しやすくなります。同名でも内容が異なれば自動で別名を付け、元のファイルを保持します。ロゴ一覧の背景は既定で透明ですが、各アイコン自体の背景色は残ります。

`--size 320x180` のように長方形のキャンバスも指定できます。元の縦横比や余白を保ったまま、キャンバスのサイズを統一します。サイズ指定のない SVG には有効な viewBox が必要です。ICO は固定の 7 サイズを含みます。SVG 形式のロゴ一覧は各画像を埋め込んでスタイルの干渉を防ぎ、ブラウザでそのまま使えます。個別に編集する場合は元のファイルも残してください。

</details>

<details>
<summary><strong>React で使う</strong></summary>

```jsx
import LucideCameraDefault from "./svg-icons/LucideCameraDefault.jsx";

export function CameraButton() {
  return <button aria-label="拍照"><LucideCameraDefault width={24} height={24} aria-hidden /></button>;
}
```

ID を含むアイコンには [React 18 以降の useId](https://react.dev/reference/react/useId) を使い、コンポーネントごとにグラデーションやクリッピングの参照を分離します。埋め込みスタイルシートは先にインラインスタイルに変換してください。動的 SVG、外部画像、スクリプトには対応していません。静的ファイルには基本的な検査を行いますが、出所が不明なファイルは取り込む前に内容を確認してください。

</details>

## <a name="出力とトラブルシューティング" href="#出力とトラブルシューティング"><img src="../.github/readme/headings/ja/help.svg" alt="出力とトラブルシューティング"></a>

- 標準出力は JSON です。成功した項目には `file` と `exports` が含まれます。終了コードは 0 が成功、1 が一部の未取得または変換失敗、2 が引数または処理全体のエラーです。指定した版がなくても、成功した項目は出力します。レンダリングライブラリがない場合は、上の手順で導入してから再度書き出してください。
- PNG は既定で 512×512 です。プレビュー、変換、ZIP 作成時には `sources.json` に出典、ファイル名、ライセンス情報、入手可能なブランドガイドラインが記録されます。ZIP にはこの一覧が含まれ、中国ブランドカタログのアイコンでは個別ファイルとしても保存されます。圧縮でパス座標の精度を落とさないため、削減量が 0 バイトの場合もあります。
- オンラインカタログのキャッシュは 6 時間有効です。`--refresh` で直ちに更新できます。スクリプトがリクエストするのは公開アイコンとカタログのみです。提供元には取得先のパスが伝わります。ローカル入力だけの場合は通信しません。
- リポジトリのルートで `python -B -m unittest discover -s tests -v` を実行すると、オフラインテストが走ります。オプションのレンダリングライブラリがない場合は、バイナリ形式のテストをスキップします。

## <a name="出典とライセンス" href="#出典とライセンス"><img src="../.github/readme/headings/ja/licenses.svg" alt="出典とライセンス"></a>

本プロジェクト独自のコードとドキュメントは [MIT](../LICENSE) ライセンスで公開しています。各ブランドのロゴや素材には個別の利用条件があります。アイコン名をクリックして出典を確認するか、[ライブラリ](https://svg.quizwink.com/?lang=ja)のページ下部から出典一覧をダウンロードしてください。

<details>
<summary><strong>アイコン、フォント、利用条件</strong></summary>

Web 版の追加アイコンには [@thesvg/icons 4.1.10](https://www.npmjs.com/package/@thesvg/icons/v/4.1.10)、[@lobehub/icons-static-svg 1.107.0](https://www.npmjs.com/package/@lobehub/icons-static-svg/v/1.107.0)、[lucide-static 1.96.0](https://www.npmjs.com/package/lucide-static/v/1.96.0) を使用しています。theSVG からの追加分は、このバージョンで CC0-1.0 と明記されたアイコンに限定しています。利用前に各ブランドのガイドラインをご確認ください。

- Web 版の中国ブランドに追加したカラーロゴは [SVGLOGO](https://github.com/HeyHuazi/SVGLOGO#版权声明) 提供で、学習・参考目的に限られます。同プロジェクトの MIT ライセンスは各ブランドの商標権を対象にしていません。利用前に許諾をご確認ください。
- 線画アイコンは [Arcticons](https://github.com/Arcticons-Team/Arcticons) の [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)、シルエットは [nullice の NViconsLib](https://github.com/nullice/NViconsLib_Silhouette) の [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) に基づきます。クレジットと該当するライセンス情報を残してください。
- 銀聯と財付通のアイコンは [Payment Webfont China](https://github.com/orzFly/payment-webfont-cn) が提供しています。プロジェクトの商標に関する注意事項をご確認ください。
- 中国ブランドカタログの UI と AI 関連のアイコンは [Tencent TDesign](https://github.com/Tencent/tdesign-icons) と [Lobe Icons](https://github.com/lobehub/lobe-icons) が提供しています。ダウンロード時には該当する [TDesign ライセンス](../skills/svg-picker/scripts/LICENSE-tdesign.txt) と [Lobe Icons ライセンス](../skills/svg-picker/scripts/LICENSE-lobe.txt) を残してください。
- [抖音の横長ロゴ](https://lf3-static.bytednsdoc.com/obj/eden-cn/ulkphgeh7nuvspognuhbo/douyin_web/img/images/logo-horizontal.svg) は必要に応じてブランドの静的コンテンツ配信元から取得します。本プロジェクトの MIT ライセンスはブランドロゴには適用されません。
- [theSVG](https://github.com/glincker/thesvg) はブランドやクラウドサービスのカタログを提供し、独自の[公式 Skill](https://github.com/glincker/thesvg/tree/main/skills/thesvg) も公開しています。[各ライセンス](https://github.com/glincker/thesvg/blob/main/LICENSING.md)をご確認ください。
- [Simple Icons](https://github.com/simple-icons/simple-icons) は単色のブランドアイコンを提供しています。[ブランドに関する注意事項](https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md)をご覧ください。
- [Lucide](https://lucide.dev/license) は UI アイコンを提供しています。書き出したファイルに付属する [Lucide と Feather のライセンス文](../skills/svg-picker/scripts/LICENSE-lucide.txt)は、再配布時にも残してください。

Web 版では中国語に [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc)、英数字に [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope) を使用しています。両フォントとも本サイトでホストし、SIL Open Font License 1.1 に基づき [Noto Sans SC のライセンス](../docs/fonts/OFL-NotoSansSC.txt)と [Manrope のライセンス](../docs/fonts/OFL-Manrope.txt)を同梱しています。

各言語版の見出しには[源ノ角ゴシック](https://github.com/adobe-fonts/source-han-sans) Heavy と Manrope ExtraBold を使い、[生成スクリプト](../tools/build_headings.py)で文字を SVG のパスに変換しています。

</details>

<details>
<summary><strong>メンテナー向けのライブラリ再構築手順</strong></summary>

`skills/svg-picker/requirements.txt` の依存パッケージを導入し、リポジトリのルートで `python tools/build_catalog.py` を実行します。スクリプトは指定バージョンをダウンロードし、アーカイブを検証して `docs/catalog/` を生成します。中国語の別名は [tools/search.txt](../tools/search.txt)、追加した中国ブランドの出典と検索語は [tools/domestic.txt](../tools/domestic.txt) にあります。`python -m http.server 8000 --directory docs` を実行後、[ローカルプレビュー](http://localhost:8000/)を開きます。

UI の文言を変更したり、中国ブランドを追加したりした場合は、[フォントのビルドスクリプト](../tools/build_fonts.py)冒頭のバージョン指定に従ってフォントを用意し、`python tools/build_fonts.py FONT_DIR` で Web フォントのサブセットを再生成できます。不足する文字にはブラウザがシステムフォントを使用します。

</details>

## <a name="contact" href="#contact"><img src="../.github/readme/headings/ja/contact.svg" alt="WeChat"></a>

公式アカウントで更新情報をお届けします。友だち追加にはメインのアカウントを、追加できない場合は予備をお使いください。

<table>
  <tr>
    <th align="center" width="256">公式</th>
    <th align="center" width="256">メイン</th>
    <th align="center" width="256">予備</th>
  </tr>
  <tr>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat-official.png"><img src="../docs/qrcodes/wechat-official.png" width="172" alt="公式"></a></td>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat.jpg"><img src="../docs/qrcodes/wechat.jpg" width="214" alt="メイン"></a></td>
    <td align="center" valign="middle"><a href="../docs/qrcodes/wechat-backup.jpg"><img src="../docs/qrcodes/wechat-backup.jpg" width="214" alt="予備"></a></td>
  </tr>
</table>

## <a name="support" href="#support"><img src="../.github/readme/headings/ja/support.svg" alt="開発を応援"></a>

下の二つの QR コードは寄付専用です。ご支援ありがとうございます。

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
  <a href="https://svg.quizwink.com/?lang=ja"><strong>オンラインライブラリ</strong></a> &nbsp;·&nbsp; <a href="#インストール">Skill の導入</a> &nbsp;·&nbsp; <a href="#プロンプト集">プロンプトをコピー</a> &nbsp;·&nbsp; <a href="https://github.com/taorobotics/svg-picker/releases">リリース</a> &nbsp;·&nbsp; <a href="../LICENSE">MIT</a>
</p>

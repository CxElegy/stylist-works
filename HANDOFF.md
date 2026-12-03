# 引き継ぎメモ（ほかの AI・セッション向け）

最終更新：2026-12-01。この文書は、ここまでに何を作り、依頼主が何を言い、どこに何があるかをまとめたものです。細かい経緯は各 `verify/` の記録にあります。

## これは何か
スタイリスト **伊藤あかり（Akari Ito）** の作品集サイト。URL だけで仕事と人柄が伝わり、問い合わせにつながること。見る人の多くはスマホ。静的サイト（HTML / CSS / 素の JS、ビルドなし）、GitHub Pages で公開。

- 総合ページ（全部の版の入口）：https://cxelegy.github.io/stylist-works/
- ロゴ案：https://cxelegy.github.io/stylist-works/logo.html
- 作業ブランチ：`ccr-58f77975-xgz53z`（リポジトリの既定ブランチ。ここに push すると 1 分ほどで公開される）

## 依頼主の決まり（守ること）
- 返事は依頼主の言葉で（中国語か日本語）、短く平易に。**作業が終わるたびに、ロゴのページと総合ページの 2 つのリンクを必ず送る。**リンクは公開が反映されてから送る（ページに `<!--vNN-時刻-->` の印を入れ、公開 URL に出るまで待つ）。
- 参考は**画像で**見せる（文字だけの説明は不可）。
- 写真の人物・服・文字を**切らない**（`object-fit: cover` を写真に使わない）。
- 作った文句・数字・雑誌名やブランド名を飾りに使わない。本文は `data/*.js` にあるものだけ。言語は日本語＋英語のジャンル名。
- 進め方は REA か Craft Anything（`personal-aesthetic-cxelegy/tools/replicate/METHOD.md`）。作ったら自分で手本と並べて見比べ、足りない所を正直に書く。
- ページの名前：**13 で止める**（14 は作らない）。13 の中は、おすすめ順に A, B, C…。依頼主の評価が低い版は 13Z（最後）。12 の系列は 12A〜12N。
- ロゴに**猫は入れない**（依頼主が消すよう指示）。
- クラウド環境の設定は作らない・変えない。PR は作らない。上書きアップロード用の URL や鍵はファイルに書かない。
- 素材を画像生成に頼らない：ガラスなどの質感は **three.js の考え方で作る**（Gemini で作らせない）。

## 再現するときの手順（依頼主の指示、2026-12-03）
手本を拡大して部品ごとに数える → 部品を1つずつ作る → 同じ数え方で点検 → 10 点満点で自己評価 → **7 未満は作り直す**。全体の点検と作り直す順番は `verify/AUDIT.md`。

## 依頼主の質感の見方（2026-12-03 に学んだこと）
質感は「全体の雰囲気」ではなく**部分ごとの違い**で見る。ふち・面・角を別々に拡大して、それぞれが何枚の区画に分かれ、どれが不透明でどれが透けるかを数える。均一に塗ると「ひとかたまり」に見えて不合格。きらきら＝不透明な白と透ける白が、はっきりした境目で隣り合うこと。作ったら同じ数え方で自分の絵を点検する（`verify/investigations/logo.md` 第29案）。

## ページの地図
| 系列 | ファイル | 中身 |
|---|---|---|
| 最初の案 | `a-bold.html` `b-cool.html` `c-simple.html` `v2.html` | 1A〜1C、2A |
| 11 | `r1-gregor.html` `r2-julia.html` `r3-friends.html` `r4-snog.html` | 参考サイト 4 つを調べて作り直した版（11A〜11D） |
| 12 | `12a.html`〜`12i.html` | 11 の部品の組み合わせ |
| | `12j.html` | 12C（真ん中の名前の上を写真が流れる）＋選ばれたロゴ **N1** |
| | `12k.html` | ブランド公式サイトの版式＋**切り抜いた人物**が巨大なロゴの前に立つ |
| | `12l.html` | 12K ＋ 指す・離すの動き |
| | `12m.html` | 12L ＋ スクロールの動き 9 種類 |
| | `12n.html` | 12J ＋ うすい地紋（7 種類を切り替え） |
| 13 | `13a.html` | 細い「AKARI」「ITO」が左右、真ん中に切り抜き |
| | `13b.html` | 新聞の一面 |
| | `13c.html` | 斜めに重なるカード |
| | `13d.html` | 女性服サイトの版式（COLD / WARM） |
| | `13e.html` | 名前をなぞると写真が落ちる |
| | `13z.html` | 切り片のポスター（評価が低い） |
| | `13-assets.html` | 素材待ちの 3 案（13J〜13L）の説明 |
| ロゴ | `logo.html` | ロゴ案の一覧（3 つのボタンで評価、質感のタブ） |
| | `logo-glass.html` | **いまの本線**：N1 に手本「A」の透明ガラス（第4版＝平面の SVG、`tools/glass2d.py`。手本と並べて点検表つき） |
| | `logo-materials.html` | 質感を細部まで再現した第2周（透明・アクリル・プリズム・樹脂。手本／再現／点検表／自己評価。`tools/glass2d.py`） |
| | `logo-frost.html` | N1 のすりガラス（backdrop-filter を字の形で切り抜く。F1＝字がすりガラス、F2＝すりガラスの板＋白い字） |
| | `logo-3d.html` | three.js の質感 7 種類（立体で回る版） |
| | `logo-breakout.html` | 写真を太い字の中に入れ、切り抜いた人物が字の外へはみ出す版（`tools/logo_breakout.py`、位置の表 `data/cutbox.json`。手前の部分だけの切り抜きは `tools/depth_front.py` が奥行きを推定して作る → `images/breakout/`） |
| | `logo-7.html`〜`logo-22.html` | 前の案 |
古い URL（`14a.html` など）は新しい名前へ自動で移る。

## ロゴについて
- 依頼主と家族が選んだのは **N1**（2 行、上が小さく太い「AKARI」、下が大きい「ITO」、幅をそろえる。Bodoni Moda）。
- 作り方：`tools/lettering*.py` が書体の輪郭から SVG を作る。`python3 tools/logo_page.py` で `logo.html` を作り直す（要 `fonttools brotli pillow numpy scipy potracer`）。
- いま進めていること：N1 を、小红书「设计师词典 25｜透明与半透明质感」の表紙の **A（Transparent）** と同じ透明ガラスに。依頼主の評価は、平面の重ね＝低い、立体で回す版＝2 点（「3D に見せたいのではない。平らに見たときに手本と同じに」「とても透けるが、透けない所もある」）。`logo-glass.html` が 3 回目で、Claude の自己評価 6.5。残る差は `verify/investigations/logo.md` の最後。
- 記録：`verify/investigations/logo.md`（第 6 案から順に、依頼主の言葉・却下の理由・自己審査）。

## 主な道具
| 道具 | 役目 |
|---|---|
| `tools/lettering.py` ほか `lettering_*.py`、`catlogo*.py` | ロゴの SVG を作る部品 |
| `tools/logo_page.py` | ロゴ案の一覧ページを作る（点数 `SC`、消した案 `DROP` もここ） |
| `tools/lettering_glass.py` | SVG のフィルターによる質感（平面版） |
| `tools/cutout.py` | 人物の切り抜き（rembg / BiRefNet）→ `images/cutout/`、対応表 `data/cutouts.js` |
| `tools/sizes.py` `tools/thumbs.py` | 写真の大きさ表・小さい画像 |
| `assets/vendor/three/` | three.js r170（同梱。外部への通信なし） |

## データ
- `data/works.js`（作品 102 点）、`data/selection.js`（ジャンルと選んだ写真）、`data/profile.js`（名前・紹介。**経歴とメールはまだ仮**）、`data/sizes.js` `data/thumbs.js` `data/cutouts.js` `data/logo3d.js`。

## 記録の場所
- `verify/specs/*.md`：版ごとの規格と確認結果（合格・不合格・未確認）。
- `verify/investigations/*.md`：調べたこと。ロゴは `logo.md`。
- `CLAUDE.md`：アップロード先のサーバーの使い方。

## まだ決まっていない・足りないこと
- 2026-12-03：リポジトリが一時非公開になり GitHub Pages が止まった（全体が 404）。依頼主が公開に戻し、Settings → Pages を GitHub Actions にして復旧。また 404 になったら、まずここを確かめる：https://github.com/cxelegy/stylist-works/settings/pages
- どの版を本番にするか。本番の URL（いまは `index.html` が選ぶためのページ）。
- 経歴・メール・Instagram の本物の内容。
- ロゴ：透明ガラスの仕上げ（上の「いま進めていること」）。依頼主の 3 段階の評価はまだ届いていない。
- 13J〜13L（撕纸・纸胶带・晾衣绳）：依頼主が用意する素材画像を待っている。
- 13F 以降の案（本の背の列、軌道の輪、印刷物のカード、暦の格子）：未着手。
- 12N の地紋：ほかの公式サイトの実物との見比べはしていない。
- どの版も確認は模擬ブラウザ（Playwright）だけ。実機・Safari は未確認。多くの版で独立復査をしていない。

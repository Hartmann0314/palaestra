# palaestra — デジタルフォレンジック演習ラボ

VM やツールのインストールなしに、ブラウザだけでデジタルフォレンジックのハンズオンを体験できる演習環境です。証拠データはページを開いたときに JavaScript で組み立てられ、擬似ターミナルにコマンドを打って解析します。データは外部に送信されません。

## 使い方

`index.html` をブラウザで開くだけで動きます。

- 各演習の手順をターミナルで完了すると、設問に回答できるようになります。
- `help` でコマンド一覧、`hint` で次の手順のヒントを表示します。
- 進捗はブラウザの localStorage に保存されます。

## シナリオ(事件番号 2026-1120)

研究開発部の社外秘図面「AURORA」の流出疑い。従業員 sato の業務PCを調べます。

| # | 演習 | 主なツール(擬似実装) |
|---|---|---|
| 1 | イメージ取得 | lsblk, dmesg, blockdev, dd, dc3dd |
| 2 | 証拠保全 | sha256sum |
| 3 | ファイル解析 | fsstat, fls, icat, file, xxd(The Sleuth Kit 風) |
| 4 | 削除ファイル | fls -d, istat, icat |
| 5 | カービング | sigfind, dd, foremost |
| 6 | タイムライン | grep, date(UTC / JST 変換) |
| 7 | ブラウザ履歴 | sqlite3(WebKit 時刻の変換) |
| 8 | メモリ解析 | Volatility 3 / 2, Rekall(pstree, netscan, cmdline …) |
| 9 | 操作・実行履歴 | consoles, cmdscan, shellbags, shimcache, amcache |
| 10 | ステガノグラフィ | pngcheck, exiftool, zsteg, getfattr(NTFS ADS) |

調査の途中で外部への不審な通信や不審な実行ファイルを見つけると、**分岐:マルウェア調査**(B1 メール解析、B2 添付ファイル、B3 実行の痕跡、B4 C2 通信、B5 LOTL 活動)が始まります。最後に報告書ページで時系列・IOC・結論をまとめます。

## macOS 編

調査対象を macOS にした版が `macos/` にあります(`macos/index.html`、事件番号 2026-1207)。詳しくは [macos/README.md](macos/README.md) を参照してください。

## ファイル構成

```
index.html          ビルド済みの完成版(これを開く)
src/src.html        編集用のソース(画像部分は %%JPG%% という印)
src/blueprint.b64   カービング演習で復元する JPEG(Base64)
build.py            src から index.html を作り直すスクリプト
```

ソースを編集したら、次のコマンドで `index.html` を作り直します。

```bash
python3 build.py
```

主なデータは `src/src.html` 内の配列にまとまっています。

- 設問: `QS` / 手順: `STEPS` / 演習の説明: `MS`
- イベントログ: `EV` / ブラウザ履歴: `HIST`
- メモリの内容: `PROCS`, `NET`, `CON_SATO`, `CON_ATK`, `BAGS`
- ステガノグラフィで隠す文字列: `STEG_MSG`
- 分岐が始まる条件: `checkBranch`

## 注意

- 教材用に簡略化したファイルシステム(FAT 風)やログ形式を使っています。コマンドは主なオプションのみ対応の擬似実装です。
- `memory.raw` は本物のメモリイメージではなく、Volatility などの出力を模した教材用データです。
- マルウェア検体は文字列を埋め込んだだけの実行できないダミーです。
- 登場する人物・組織・ドメインは架空です。ドメインは `.example`、IP アドレスは文書用の範囲(192.0.2.0/24、198.51.100.0/24、203.0.113.0/24)のみを使っています。
- ステガノグラフィ演習の画像は「MITRE」の文字を描いただけの代替画像で、実際のロゴではありません。

## ライセンス

MIT License(`LICENSE` を参照)

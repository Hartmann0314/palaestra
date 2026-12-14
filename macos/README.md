# palaestra macOS 編 — デジタルフォレンジック演習ラボ

Windows 編(リポジトリ直下の `index.html`)と同じ形式で、調査対象を **macOS** にした演習です。ブラウザだけで動き、データは外部に送信されません。ターミナルは解析用 Mac の zsh を模しており、`diskutil`、`log show`、`shasum`、BSD 版 `date` など macOS のコマンドで解析します。

## 使い方

`macos/index.html` をブラウザで開くだけで動きます。`help` でコマンド一覧、`hint` で次の手順のヒントを表示します。進捗は localStorage(`fdlab-mac-progress-v1`)に保存され、Windows 編とは別に管理されます。

## シナリオ(事件番号 2026-1207)

研究開発部デザイン担当の木村(kimura)による、新製品「KESTREL」の設計データ持ち出しの疑い。押収した USB メモリと、稼働中の MacBook Pro(Apple M4 Pro、macOS 26.1)から論理的に収集した証拠を調べます。USB メモリのシリアル番号と連絡先は Windows 編の事件 2026-1120 とつながっています。

| # | 演習 | 主なツール(擬似実装) |
|---|---|---|
| 1 | イメージ取得 | diskutil list / info、system_profiler、dd(/dev/disk4 と /dev/rdisk4)、dc3dd |
| 2 | 証拠保全 | shasum -a 256、md5 |
| 3 | ファイル解析 | fsstat、fls、icat、file、AppleDouble(._ ファイル)と kMDItemWhereFroms |
| 4 | 削除ファイル | fls -d、istat、icat、.DS_Store(gstrings -e b) |
| 5 | カービング | sigfind、dd、foremost、open |
| 6 | 統合ログ | log show --archive --predicate、TZ による表示時刻の違い |
| 7 | Safari 履歴 | sqlite3(history_items と history_visits の JOIN、Mac 絶対時間の変換) |
| 8 | ライブレスポンス | UAC で収集した ps / lsof / launchctl list |
| 9 | 操作履歴 | .zsh_history(EXTENDED_HISTORY)、date -r、FSEvents |
| 10 | ステガノグラフィ | pngcheck、exiftool、zsteg、xattr、mdls(Finder コメント) |

不審な通信や LaunchAgent を見つけると **分岐:マルウェア調査** が始まります(B1 メール解析、B2 添付アプリの表層解析(codesign / spctl / plutil)、B3 Endpoint Security(eslogger)による実行と永続化、B4 Zeek による C2 通信、B5 macOS 標準コマンドによる LOTL 活動)。最後に報告書ページで時系列・IOC・結論をまとめます。

## ファイル構成

```
macos/index.html     ビルド済みの完成版(これを開く)
macos/src/src.html   編集用のソース(画像部分は %%JPG%% という印)
macos/build.py       src から index.html を作り直すスクリプト(画像は ../src/blueprint.b64 を共用)
```

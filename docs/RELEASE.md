# 配布

[GitHub Releases](https://github.com/tanahata/exif-date-sync/releases)でmacOS用ZIPとAndroid用APKを配布します。導入手順と既知の制約は[README](../README.md)を、SHA-256は各リリースを参照してください。

## 正式アイコンと再ビルド

- 正式V3原稿：[assets/icons/exif_date_sync_icon_v3_corners_clean.png](../assets/icons/exif_date_sync_icon_v3_corners_clean.png)（1254×1254 PNG、1,439,746バイト）。SHA-256：`edda9fbbd569dacfece556769597912b366fc7561ba9f29c235944e1ab6595c0`。Google Driveからの取得は不要です。
- ホスト生成にはFlutter、Python 3.9以上とPillow 9.1以上が必要です。MacはXcode、AndroidはFlutter対応のAndroid SDK等も必要です。Pillowが未導入の場合は仮想環境（例：`python3 -m venv .venv`、`source .venv/bin/activate`、`python3 -m pip install "Pillow>=9.1"`）を使用し、仮想環境はGitに登録しないでください。
- Macでは `bash scripts/generate_macos_host.sh`、Androidでは `bash scripts/generate_android_host.sh` を実行します。両スクリプトは正式原稿のSHA-256を照合し、MacのAppIconカタログとAndroidの5密度用PNGおよびAndroid 8以降のadaptive iconを生成します。Androidは専用のmipmap名を使い、テンプレートのアイコンを参照しません。
- 続けて各OSのFlutterビルドを実施し、MacのDock/FinderとAndroidの円形・角丸ランチャーで正式アイコンを確認してください。2026-12-03に、原稿とスクリプトのGit blobを照合したテスト用ホストで12サイズの生成・再適用時の出力一致・原稿のSHA-256不一致時の停止と生成物保持を確認済みです。開発候補の実機検証範囲は[試験手順](WORK_TEST_RUNBOOK.md)を参照してください。
- 同じ回帰試験を `python3 tests/test_app_icon.py -v` で再実行できます。実原稿と生成スクリプトを一時ディレクトリへコピーし、模擬ホストでAndroid 5密度・Mac 7サイズ、マニフェスト参照、再適用時の一致、原稿破損時の停止・生成物保持を確認します。Flutter・Xcode・Android SDK・実機・CIは不要です。2026-12-03、Git blob一致を確認した原稿とスクリプトで3件すべて合格（Pillow 12.3.0）。
- Mac ZIPは、ビルドした `exif_date_sync.app` を別の作業フォルダに `EXIF Date Sync.app` としてコピーし、`ditto -c -k --sequesterRsrc --keepParent "EXIF Date Sync.app" "EXIF Date Sync-macOS.zip"` で梱包します。アプリ内の実行ファイル名、Bundle ID、Undo保存先は変更しません。
- 公開済みv0.1.0のReleaseは変更しません。

## 依存ロックと検証

`pubspec.lock` は追跡済みです。依存変更を意図しないビルドではロックを維持し、ホスト生成後の差分と使用したFlutter/Dartの版を確認してください。実機での書き込みには試験版と画像のコピーを使います。

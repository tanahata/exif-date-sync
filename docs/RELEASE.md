# 配布

[GitHub Releases](https://github.com/tanahata/exif-date-sync/releases)でmacOS用ZIPとAndroid用APKを配布します。導入手順と既知の制約は[README](../README.md)を、SHA-256は各リリースを参照してください。

## 正式アイコンと再ビルド

- 正式V3原稿：[assets/icons/exif_date_sync_icon_v3_corners_clean.png](../assets/icons/exif_date_sync_icon_v3_corners_clean.png)（1254×1254 PNG、1,439,746バイト）。SHA-256：`edda9fbbd569dacfece556769597912b366fc7561ba9f29c235944e1ab6595c0`。Google Driveからの取得は不要です。
- ホスト生成にはFlutter、Python 3.9以上とPillow 9.1以上が必要です。MacはXcode、AndroidはFlutter対応のAndroid SDK等も必要です。Pillowが未導入の場合は仮想環境（例：`python3 -m venv .venv`、`source .venv/bin/activate`、`python3 -m pip install "Pillow>=9.1"`）を使用し、仮想環境はGitに登録しないでください。
- Macでは `bash scripts/generate_macos_host.sh`、Androidでは `bash scripts/generate_android_host.sh` を実行します。両スクリプトは正式原稿のSHA-256を照合し、MacのAppIconカタログとAndroidの5密度用PNGを生成します。Androidは専用のmipmap名を使い、テンプレートのアイコンを参照しません。
- 続けて各OSのFlutterビルドを実施し、MacのDock/FinderとAndroidの円形・角丸ランチャーで正式アイコンを確認してください。2026-12-03時点ではテスト用ホストでPNG生成・再適用を確認済み、実Flutterビルドと実機表示は未確認です。
- 公開済みv0.1.0のReleaseは変更しません。依存ロックとSDKバージョンの再現条件は次の実ビルドで確認します。

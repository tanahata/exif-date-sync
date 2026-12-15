# 配布

[GitHub Releases](https://github.com/tanahata/exif-date-sync/releases)でmacOS用ZIPとAndroid用APKを配布します。導入手順と既知の制約は[README](../README.md)を、SHA-256は各リリースを参照してください。

## 正式アイコンと再ビルド

- 正式V3原稿：[assets/icons/exif_date_sync_icon_v3_corners_clean.png](../assets/icons/exif_date_sync_icon_v3_corners_clean.png)（1254×1254 PNG、1,439,746バイト）。SHA-256：`edda9fbbd569dacfece556769597912b366fc7561ba9f29c235944e1ab6595c0`。Google Driveからの取得は不要です。
- ホスト生成にはFlutter、Python 3.9以上とPillow 9.1以上が必要です。MacはXcode、AndroidはFlutter対応のAndroid SDK等も必要です。Pillowが未導入の場合は仮想環境（例：`python3 -m venv .venv`、`source .venv/bin/activate`、`python3 -m pip install "Pillow>=9.1"`）を使用し、仮想環境はGitに登録しないでください。
- Macでは `bash scripts/generate_macos_host.sh`、Androidでは `bash scripts/generate_android_host.sh` を実行します。両スクリプトは正式原稿のSHA-256を照合し、MacのAppIconカタログとAndroidの5密度用PNGを生成します。Androidは専用のmipmap名を使い、テンプレートのアイコンを参照しません。
- 続けて各OSのFlutterビルドを実施し、MacのDock/FinderとAndroidの円形・角丸ランチャーで正式アイコンを確認してください。2026-12-03に、原稿とスクリプトのGit blobを照合したテスト用ホストで12サイズの生成・再適用時の出力一致・原稿のSHA-256不一致時の停止と生成物保持を確認済みです。実Flutterビルドと実機表示は未確認です。
- 同じ回帰試験を `python3 tests/test_app_icon.py -v` で再実行できます。実原稿と生成スクリプトを一時ディレクトリへコピーし、模擬ホストでAndroid 5密度・Mac 7サイズ、マニフェスト参照、再適用時の一致、原稿破損時の停止・生成物保持を確認します。Flutter・Xcode・Android SDK・実機・CIは不要です。2026-12-03、Git blob一致を確認した原稿とスクリプトで3件すべて合格（Pillow 12.3.0）。
- Mac ZIPは、ビルドした `exif_date_sync.app` を別の作業フォルダに `EXIF Date Sync.app` としてコピーし、`ditto -c -k --sequesterRsrc --keepParent "EXIF Date Sync.app" "EXIF Date Sync-macOS.zip"` で梱包します。アプリ内の実行ファイル名、Bundle ID、Undo保存先は変更しません。
- 公開済みv0.1.0のReleaseは変更しません。

## 初回の依存ロック確定（実環境で未実施）

- 実際に使用するMacのFlutter環境で `flutter --version` を確認し、Flutter・Dartの版を記録する。過去の実環境の正確な版は未確認のため推測で指定しない。
- PRのソースを独立した作業コピーで取得し、`flutter pub get` を実行して `pubspec.lock` を生成する。Git除外は解除済み。実際に生成されたファイルのみを追跡し、手で架空のlockを作らない。
- 両ホスト生成・`flutter analyze`・`flutter test`・関連ビルドを行い、`git diff` で依存ロック・ホスト再生成の意図しない変更がないことを確認する。ビルドに使用したFlutter/Dartの版をこの文書に記録し、Android SDK・Xcode等は実際の利用条件を変更時に更新する。
- 既存の署名鍵・写真・Undo・インストール済みアプリは変更せず、専用試験環境で検証する。新しいReleaseを作成しない。

# 開発ガイド

- 現行仕様は `docs/SPEC.md`、試験手順は `docs/WORK_TEST_RUNBOOK.md`、配布情報は `docs/RELEASE.md` を参照してください。
- 日時表示には `lib/photo_date_format.dart`、共通プレビューには `lib/photo_preview_dialog.dart` を使います。
- 書き込み試験には合成画像か試験用コピーを使ってください。

## 正式アイコン管理（2026-12-03 整備）

- 正式V3原稿は `assets/icons/exif_date_sync_icon_v3_corners_clean.png`。SHA-256は `edda9fbbd569dacfece556769597912b366fc7561ba9f29c235944e1ab6595c0`。再生成・別案採用・他アプリのアイコン流用は禁止。
- 両OSホスト生成スクリプトは `scripts/apply_app_icon.py` で正式原稿を照合し、必要サイズへ変換する。Python 3.9以上とPillow 9.1以上が必要。生成ホストや試作画像、個人写真、署名鍵、配布APK/ZIPはGitに登録しない。
- 原稿・スクリプトのGit blobを照合し、テスト用ホストでPNG生成・再適用時の出力一致・SHA-256不一致時の生成物非変更を確認。MacとAndroidの表示確認・試験手順は `docs/WORK_TEST_RUNBOOK.md` を参照。既存v0.1.0 Releaseは変更しない。手順は `docs/RELEASE.md`。

## 構成・永続データの保守（2026-11-20共通化）

- 現行は `android/*.kt`・`macos/*.swift` をGit追跡し、`scripts/generate_android_host.sh`・`scripts/generate_macos_host.sh` でFlutterのOSホストを生成する方式。生成ホストは引き続きGit除外する。`pubspec.lock` の除外は解除済み。実環境のFlutter/Dart版を確認し、`flutter pub get` で生成したロックを追跡する（未生成）。再生成後の差分と対象試験を確認する。
- 既存の `dev.exifdatesync` 系アプリ識別子・Kotlin package・MethodChannelの `dev.exifdatesync/storage_probe` を、共通の新規アプリ命名規則 `net.tameha.*` に合わせて改名しない。
- 最新1回のUndo履歴はmacOSがアプリサポート領域の `EXIFDateSync/last-batch.json`、Androidがアプリ専用 `last_batch_mtime.sqlite`。どちらも**一時キャッシュではない**。構成整理、再生成、更新時に削除・初期化しない。既存ユーザーの写真は試験に使わず、専用コピーを使う。
- 正式V3アイコンの再生成・表示確認は上記に従う。公開済みv0.1.0の配布物を変更しない。
- 横断の配置・命名・データ管理方針はPrivateリポジトリ `tanahata/app-dev-rules-private` の `rules/07-repository-and-data.md`。読めない環境でも、本ファイルと公開の`docs/`を優先し、読めない規約を推測して実装しない。

# 試験手順

Flutterの画面・ユニットテストは `flutter test` で実行できます。
実機の書き込み試験には専用フォルダに置いた画像コピーを使います。更新後の変更日時と、アプリ再起動後にUndoした場合の元の変更日時を確認します。画像のSHA-256も更新の前後で照合します。

macOSの書き込み試験にはDebugビルドを使用します。DebugのUndoはアプリサポートの `EXIFDateSync-Debug/last-batch.json` に保存され、配布版の `EXIFDateSync/last-batch.json` は読み書きしません。Profile・Releaseのビルドで書き込み試験は行わないでください。

## 開発候補の検証（2026-12-23）

- Mac・Android統合後：Flutterテスト32件とアイコンテスト3件が合格。アイコンテストは `python3 tests/test_app_icon.py -v` で再実行できます。
- Mac：Swiftの撮影日時判定19項目が合格。隔離ビルドの起動、合成ファイルでの更新・中断・復元を確認しました。
- Android：QA専用IDで初期画面、フォルダ選択後の一覧、合成JPEG1枚の日時更新とUndoを確認。復元した変更日時は元の秒値と一致しました。V3 adaptive iconは実機ランチャーで確認済みです。

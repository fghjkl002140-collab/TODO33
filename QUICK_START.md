# 🚀 クイックスタートガイド

## 現在の状態

✅ **アプリは完成しています！**  
現在、ローカル環境で http://localhost:5001 で動作中です。

## 📁 プロジェクト構成

```
TODO２３/
├── app.py                      # Flaskアプリケーション（メイン）
├── sheets_handler.py           # Googleスプレッドシート連携
├── requirements.txt            # Python依存パッケージ
├── credentials.json            # Google API認証情報 ⚠️ Gitに含めない
├── Procfile                    # Heroku用設定
├── Dockerfile                  # Docker/Cloud Run用
├── deploy.sh                   # デプロイスクリプト 🆕
├── deploy_instructions.md      # デプロイ手順詳細 🆕
├── .gitignore                  # Git除外ファイル 🆕
├── templates/                  # HTMLテンプレート
│   ├── base.html              # ベーステンプレート
│   ├── index.html             # 一覧ページ
│   ├── add.html               # 追加ページ
│   └── edit.html              # 編集ページ
└── static/
    └── style.css              # スタイルシート
```

## 🎯 実装済み機能

- ✅ Todoの追加・編集・削除
- ✅ タイトル・内容・期日の設定
- ✅ 完了/未完了の切り替え
- ✅ Googleスプレッドシートでデータ永続化
- ✅ レスポンシブデザイン（モバイル対応）
- ✅ モダンで美しいUI

## 🖥️ ローカル実行

### 現在の実行状況
```bash
# アプリは現在 http://localhost:5001 で実行中です
# ブラウザでアクセスしてください
```

### 停止と再起動

```bash
# アプリを停止
pkill -f "python app.py"

# アプリを起動
export SPREADSHEET_ID="1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg"
export PORT=5001
python app.py
```

## 🌐 サーバーへのデプロイ

### 方法1: デプロイスクリプトを使用（簡単！）

```bash
./deploy.sh
```

このスクリプトが以下をガイドします：
1. Render（無料・推奨）
2. Railway（無料枠あり）
3. Heroku
4. Google Cloud Run
5. Git準備のみ

### 方法2: 手動デプロイ

詳細は `deploy_instructions.md` を参照してください。

## 📊 接続中のスプレッドシート

**名前**: TODO33  
**URL**: https://docs.google.com/spreadsheets/d/1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg/edit

**サービスアカウント**: `todo33@flowing-tooling-469212-n9.iam.gserviceaccount.com`

## 🔧 環境変数

デプロイ時に必要な環境変数：

```bash
SECRET_KEY=your-random-secret-key
SPREADSHEET_ID=1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg
GOOGLE_CREDENTIALS_JSON=<credentials.jsonの内容>
PORT=5001  # または任意のポート
```

## 🚨 重要事項

### セキュリティ
- ⚠️ `credentials.json` は **絶対にGitにコミットしない**
- ✅ `.gitignore` に既に設定済み
- ✅ デプロイ時は環境変数で設定

### スプレッドシートの共有
サービスアカウントがスプレッドシートにアクセスできるよう、以下のメールアドレスを**編集者**として追加済みか確認：
```
todo33@flowing-tooling-469212-n9.iam.gserviceaccount.com
```

## 📱 動作確認

1. ブラウザで http://localhost:5001 を開く
2. 「新しいTodoを追加」ボタンをクリック
3. タイトル・内容・期日を入力して保存
4. Googleスプレッドシートを開いて、データが保存されているか確認

## 🆘 トラブルシューティング

### パッケージがインストールされていない
```bash
pip install -r requirements.txt
```

### ポートが使用中
```bash
# 別のポートで起動
export PORT=5002
python app.py
```

### スプレッドシートにアクセスできない
- サービスアカウントをスプレッドシートに共有しているか確認
- Google Sheets API と Google Drive API が有効か確認

## 📚 次のステップ

1. ✅ ローカルでアプリをテスト → **完了**
2. ⏭️ Gitリポジトリにプッシュ
3. ⏭️ Render/Railway/Herokuでデプロイ
4. ⏭️ 公開URLで動作確認

---

**作成日**: 2025年10月18日  
**プロジェクト**: PythonでTodoリストアプリ  
**データベース**: Googleスプレッドシート


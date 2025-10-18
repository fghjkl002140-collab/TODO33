# Todoリストアプリのデプロイ手順

## Renderへのデプロイ（推奨・無料）

### 前提条件
- GitHubアカウント
- Renderアカウント（無料）

### 手順

#### 1. Gitリポジトリの作成
```bash
# Gitの初期化（まだの場合）
git init

# .gitignoreの作成
cat > .gitignore << 'EOF'
__pycache__/
*.pyc
*.pyo
*.log
.DS_Store
credentials.json
*.swp
*.swo
.env
EOF

# ファイルをコミット
git add .
git commit -m "Initial commit: Todo list app"

# GitHubにプッシュ（事前にGitHubでリポジトリ作成が必要）
# git remote add origin https://github.com/あなたのユーザー名/todo-app.git
# git branch -M main
# git push -u origin main
```

#### 2. Renderでのセットアップ

1. [Render](https://render.com/)にサインアップ
2. ダッシュボードで「New +」→「Web Service」を選択
3. GitHubリポジトリを連携
4. 以下の設定を入力：

   - **Name**: todo-list-app（任意の名前）
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`

5. 「Environment Variables」セクションで以下の環境変数を設定：

   ```
   SECRET_KEY = ランダムな長い文字列（例：xxxxxxxxxxxxxxxxx）
   PORT = 10000
   SPREADSHEET_ID = 1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg
   GOOGLE_CREDENTIALS_JSON = credentials.jsonの内容をそのままコピー
   ```

6. 「Create Web Service」をクリック

#### 3. credentials.jsonの内容を環境変数に設定

`credentials.json`ファイルの内容を開いて、すべてをコピーし、
Renderの環境変数 `GOOGLE_CREDENTIALS_JSON` に貼り付けます。

例：
```json
{"type":"service_account","project_id":"flowing-tooling-469212-n9",...}
```

#### 4. デプロイ完了

数分でデプロイが完了し、公開URLが発行されます：
```
https://todo-list-app-xxxx.onrender.com
```

---

## Railway へのデプロイ（推奨・無料枠あり）

### 手順

1. [Railway](https://railway.app/)にサインアップ
2. 「New Project」→「Deploy from GitHub repo」
3. リポジトリを選択
4. 環境変数を設定：
   - `SECRET_KEY`
   - `SPREADSHEET_ID`
   - `GOOGLE_CREDENTIALS_JSON`
   - `PORT`
5. 自動デプロイ開始

---

## Herokuへのデプロイ

### 手順

```bash
# Heroku CLIのインストール（まだの場合）
brew tap heroku/brew && brew install heroku

# Herokuにログイン
heroku login

# アプリを作成
heroku create your-todo-app-name

# 環境変数を設定
heroku config:set SECRET_KEY="your-secret-key"
heroku config:set SPREADSHEET_ID="1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg"
heroku config:set GOOGLE_CREDENTIALS_JSON="$(cat credentials.json)"

# デプロイ
git push heroku main

# アプリを開く
heroku open
```

---

## Google Cloud Run へのデプロイ

### 前提条件
- Google Cloud Platform アカウント
- gcloud CLI のインストール

### 手順

```bash
# プロジェクトの設定
gcloud config set project flowing-tooling-469212-n9

# Dockerfileの作成（後述）

# Cloud Runにデプロイ
gcloud run deploy todo-app \
  --source . \
  --platform managed \
  --region asia-northeast1 \
  --allow-unauthenticated \
  --set-env-vars="SPREADSHEET_ID=1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg"
```

---

## トラブルシューティング

### スプレッドシートにアクセスできない場合
- サービスアカウントのメールアドレスをスプレッドシートに共有しているか確認
  - `todo33@flowing-tooling-469212-n9.iam.gserviceaccount.com`
- Google Sheets API と Google Drive API が有効になっているか確認

### アプリが起動しない場合
- 環境変数が正しく設定されているか確認
- ログを確認してエラーメッセージを確認

### credentials.jsonが見つからない場合
- 環境変数 `GOOGLE_CREDENTIALS_JSON` に認証情報のJSON文字列を設定
- またはファイルパスを `GOOGLE_CREDENTIALS_FILE` に設定


# Todoリストアプリ

PythonとFlaskで作成されたTodoリスト管理Webアプリケーションです。データの保存にはGoogleスプレッドシートを使用しています。

## 機能

- ✨ Todoの追加・編集・削除
- 📝 タイトル、内容、期日の設定
- ✓ 完了/未完了の切り替え
- 📊 一覧表示と見やすいカードレイアウト
- 📱 レスポンシブデザイン（モバイル対応）
- 🎨 モダンで美しいUI

## セットアップ手順

### 1. 必要なパッケージのインストール

```bash
pip install -r requirements.txt
```

### 2. Google Cloud Platformの設定

#### 2-1. プロジェクトの作成
1. [Google Cloud Console](https://console.cloud.google.com/)にアクセス
2. 新しいプロジェクトを作成

#### 2-2. Google Sheets APIの有効化
1. 「APIとサービス」→「ライブラリ」を選択
2. 「Google Sheets API」を検索して有効化
3. 「Google Drive API」も検索して有効化

#### 2-3. サービスアカウントの作成
1. 「APIとサービス」→「認証情報」を選択
2. 「認証情報を作成」→「サービスアカウント」を選択
3. サービスアカウント名を入力して作成
4. 作成したサービスアカウントをクリック
5. 「キー」タブ→「鍵を追加」→「新しい鍵を作成」
6. JSON形式を選択してダウンロード
7. ダウンロードしたJSONファイルを `credentials.json` としてプロジェクトのルートディレクトリに保存

### 3. Googleスプレッドシートの作成

1. [Google スプレッドシート](https://docs.google.com/spreadsheets/)で新しいスプレッドシートを作成
2. スプレッドシート名を「TodoリストApp」にする（任意）
3. サービスアカウントのメールアドレス（`credentials.json`内の`client_email`）をスプレッドシートの共有設定で「編集者」として追加

### 4. 環境変数の設定（オプション）

以下の環境変数を設定することができます：

```bash
# シークレットキー（本番環境では必須）
export SECRET_KEY="your-secret-key-here"

# 認証情報ファイルのパス（デフォルト: credentials.json）
export GOOGLE_CREDENTIALS_FILE="path/to/credentials.json"

# または、認証情報をJSON文字列として設定
export GOOGLE_CREDENTIALS_JSON='{"type": "service_account", ...}'

# スプレッドシートID（オプション）
export SPREADSHEET_ID="your-spreadsheet-id"

# ポート番号（デフォルト: 5000）
export PORT=5000
```

## 起動方法

### ローカル環境での起動

```bash
python app.py
```

ブラウザで http://localhost:5000 にアクセス

### 本番環境へのデプロイ

#### Herokuへのデプロイ例

1. Herokuアカウントの作成とCLIのインストール

2. プロジェクトをGitリポジトリとして初期化
```bash
git init
git add .
git commit -m "Initial commit"
```

3. Herokuアプリの作成
```bash
heroku create your-app-name
```

4. 環境変数の設定
```bash
heroku config:set SECRET_KEY="your-secret-key"
heroku config:set GOOGLE_CREDENTIALS_JSON='{"type": "service_account", ...}'
```

5. Procfileの作成
```bash
echo "web: python app.py" > Procfile
```

6. デプロイ
```bash
git push heroku main
```

#### その他のプラットフォーム

- **Railway**: Githubリポジトリと連携して簡単にデプロイ可能
- **Render**: 無料プランあり、環境変数の設定も簡単
- **Google Cloud Run**: コンテナベースのデプロイ

## ファイル構成

```
.
├── app.py                  # メインアプリケーション
├── sheets_handler.py       # Googleスプレッドシート連携
├── requirements.txt        # 依存パッケージ
├── credentials.json        # Google API認証情報（要作成）
├── templates/              # HTMLテンプレート
│   ├── base.html          # ベーステンプレート
│   ├── index.html         # 一覧ページ
│   ├── add.html           # 追加ページ
│   └── edit.html          # 編集ページ
└── static/                 # 静的ファイル
    └── style.css          # スタイルシート
```

## トラブルシューティング

### エラー: `gspread.exceptions.SpreadsheetNotFound`
- スプレッドシートがサービスアカウントと共有されているか確認
- スプレッドシート名が正しいか確認

### エラー: `google.auth.exceptions.DefaultCredentialsError`
- `credentials.json`ファイルが正しい場所にあるか確認
- 環境変数が正しく設定されているか確認

### スプレッドシートにデータが保存されない
- Google Sheets APIとGoogle Drive APIが有効になっているか確認
- サービスアカウントに編集権限があるか確認

## ライセンス

MIT License

## 作成者

2025年作成


#!/bin/bash
# Todoリストアプリのデプロイスクリプト

set -e

echo "=========================================="
echo "Todoリストアプリ デプロイスクリプト"
echo "=========================================="
echo ""

# カラー出力
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# デプロイ先を選択
echo "デプロイ先を選択してください："
echo "1) Render (推奨・無料)"
echo "2) Railway (無料枠あり)"
echo "3) Heroku"
echo "4) Google Cloud Run"
echo "5) Git準備のみ（リポジトリにプッシュ）"
echo ""
read -p "選択 (1-5): " deploy_choice

case $deploy_choice in
    1)
        echo -e "${BLUE}Renderへのデプロイ準備${NC}"
        echo ""
        echo "以下の手順で進めてください："
        echo ""
        echo "1. GitHubリポジトリの作成とプッシュ"
        echo "   → このスクリプトで自動的に行います"
        echo ""
        echo "2. Renderのセットアップ"
        echo "   → https://render.com/ にアクセス"
        echo "   → New + → Web Service"
        echo "   → GitHubリポジトリを選択"
        echo ""
        echo "3. 設定："
        echo "   Build Command: pip install -r requirements.txt"
        echo "   Start Command: python app.py"
        echo ""
        echo "4. 環境変数を設定："
        echo "   SECRET_KEY: ランダムな文字列"
        echo "   SPREADSHEET_ID: 1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg"
        echo "   GOOGLE_CREDENTIALS_JSON: credentials.jsonの内容"
        echo ""
        ;;
    2)
        echo -e "${BLUE}Railwayへのデプロイ準備${NC}"
        echo ""
        echo "1. https://railway.app/ にアクセス"
        echo "2. New Project → Deploy from GitHub repo"
        echo "3. 環境変数を設定"
        echo ""
        ;;
    3)
        echo -e "${BLUE}Herokuへのデプロイ${NC}"
        echo ""
        
        # Heroku CLIのチェック
        if ! command -v heroku &> /dev/null; then
            echo -e "${RED}Heroku CLIがインストールされていません${NC}"
            echo "インストール方法："
            echo "  brew tap heroku/brew && brew install heroku"
            exit 1
        fi
        
        echo "Herokuにログインします..."
        heroku login
        
        read -p "アプリ名を入力してください: " app_name
        
        echo "Herokuアプリを作成中..."
        heroku create $app_name
        
        echo "環境変数を設定します..."
        read -p "SECRET_KEY (ランダムな文字列): " secret_key
        heroku config:set SECRET_KEY="$secret_key"
        heroku config:set SPREADSHEET_ID="1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg"
        
        if [ -f "credentials.json" ]; then
            echo "credentials.jsonを環境変数に設定中..."
            heroku config:set GOOGLE_CREDENTIALS_JSON="$(cat credentials.json)"
        else
            echo -e "${RED}credentials.jsonが見つかりません${NC}"
            exit 1
        fi
        
        echo "デプロイ中..."
        git push heroku main
        
        echo -e "${GREEN}デプロイ完了！${NC}"
        heroku open
        exit 0
        ;;
    4)
        echo -e "${BLUE}Google Cloud Runへのデプロイ${NC}"
        echo ""
        
        # gcloud CLIのチェック
        if ! command -v gcloud &> /dev/null; then
            echo -e "${RED}gcloud CLIがインストールされていません${NC}"
            echo "インストール方法："
            echo "  https://cloud.google.com/sdk/docs/install"
            exit 1
        fi
        
        echo "Google Cloud Runにデプロイ中..."
        gcloud run deploy todo-app \
          --source . \
          --platform managed \
          --region asia-northeast1 \
          --allow-unauthenticated \
          --set-env-vars="SPREADSHEET_ID=1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg"
        
        echo -e "${GREEN}デプロイ完了！${NC}"
        exit 0
        ;;
    5)
        echo -e "${BLUE}Git準備のみ${NC}"
        ;;
    *)
        echo -e "${RED}無効な選択です${NC}"
        exit 1
        ;;
esac

# Git準備
echo ""
echo "=========================================="
echo "Gitリポジトリの準備"
echo "=========================================="

# Git初期化
if [ ! -d .git ]; then
    echo "Gitを初期化中..."
    git init
fi

# ファイルを追加
echo "ファイルを追加中..."
git add .

# コミット
echo "コミット中..."
git commit -m "Deploy Todo list app" || echo "変更がありません"

echo ""
echo -e "${GREEN}Git準備完了！${NC}"
echo ""
echo "次のステップ："
echo "1. GitHubでリポジトリを作成"
echo "2. 以下のコマンドを実行："
echo ""
echo "   git remote add origin https://github.com/あなたのユーザー名/リポジトリ名.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3. 選択したデプロイサービスでリポジトリを連携"
echo ""
echo "詳細は deploy_instructions.md を参照してください"
echo ""


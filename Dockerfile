# Dockerfile for Todo List App

FROM python:3.11-slim

# 作業ディレクトリの設定
WORKDIR /app

# 依存関係ファイルをコピー
COPY requirements.txt .

# 依存関係のインストール
RUN pip install --no-cache-dir -r requirements.txt

# アプリケーションファイルをコピー
COPY . .

# ポート番号の設定
ENV PORT=8080

# アプリケーションの起動
CMD ["python", "app.py"]


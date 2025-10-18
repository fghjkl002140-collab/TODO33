# 🚀 サーバー公開ガイド（Render）

## ステップ1: GitHubにプッシュ ✅ 準備完了

### GitHubリポジトリを作成
1. https://github.com/new にアクセス
2. リポジトリ名: `todo-list-app`（任意）
3. **Public**を選択
4. **Create repository**をクリック

### プッシュコマンド
GitHubで表示されるコマンドの代わりに、以下を実行：

```bash
git remote add origin https://github.com/あなたのユーザー名/todo-list-app.git
git branch -M main
git push -u origin main
```

---

## ステップ2: Renderでデプロイ

### 1. Renderにサインアップ
- https://render.com/ にアクセス
- **Get Started for Free**をクリック
- GitHubアカウントで連携

### 2. 新しいWebサービスを作成
1. ダッシュボードで **「New +」** → **「Web Service」**をクリック
2. **「Connect a repository」**でGitHubリポジトリを選択
   - リポジトリが表示されない場合は、**Configure account**でアクセスを許可
3. `todo-list-app`リポジトリを選択

### 3. 設定を入力

| 項目 | 値 |
|------|-----|
| **Name** | `todo-list-app`（任意） |
| **Region** | `Singapore` または `Oregon` |
| **Branch** | `main` |
| **Root Directory** | （空欄） |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `python app.py` |
| **Instance Type** | **Free** を選択 |

### 4. 環境変数を設定

**Environment Variables**セクションで**Add Environment Variable**をクリックし、以下を追加：

#### 必須の環境変数

**1. SECRET_KEY**
```
ランダムな長い文字列（例：my-super-secret-key-2025）
```

**2. SPREADSHEET_ID**
```
1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg
```

**3. GOOGLE_CREDENTIALS_JSON**
```
credentials.jsonファイルの内容をそのままコピーして貼り付けてください
```

> ⚠️ **重要**: 上記のJSON全体をコピーして貼り付けてください（改行なしの1行）

**4. PORT**（オプション）
```
10000
```

### 5. デプロイを開始

1. すべての設定を確認
2. **Create Web Service**をクリック
3. デプロイが開始されます（2〜5分程度）

### 6. 公開完了！

デプロイが完了すると、以下のような公開URLが発行されます：
```
https://todo-list-app-xxxx.onrender.com
```

このURLにアクセスすれば、誰でもあなたのTodoリストアプリを使えます！

---

## ✅ チェックリスト

- [ ] GitHubリポジトリを作成
- [ ] コードをプッシュ
- [ ] Renderアカウントを作成
- [ ] Web Serviceを作成
- [ ] 環境変数を設定（SECRET_KEY, SPREADSHEET_ID, GOOGLE_CREDENTIALS_JSON）
- [ ] デプロイ完了を確認
- [ ] 公開URLで動作確認

---

## 📊 デプロイ後の確認

1. **アプリの動作確認**
   - 公開URLにアクセス
   - Todoの追加・編集・削除を試す

2. **データの確認**
   - Googleスプレッドシートでデータが保存されているか確認
   - https://docs.google.com/spreadsheets/d/1qducDrVJ2TVvAYJYsYb93z0XvNdEHNm3sDZl_lSBBqg/edit

3. **ログの確認**
   - Renderのダッシュボードで「Logs」タブを確認
   - エラーがないか確認

---

## 🔧 トラブルシューティング

### デプロイが失敗する場合

1. **Build Commandを確認**
   ```
   pip install -r requirements.txt
   ```

2. **Start Commandを確認**
   ```
   python app.py
   ```

3. **環境変数を確認**
   - すべての必須環境変数が設定されているか
   - GOOGLE_CREDENTIALS_JSONが正しくコピーされているか

### アプリが起動しない場合

1. **ログを確認**
   - Renderの「Logs」タブでエラーメッセージを確認

2. **スプレッドシートのアクセス権限を確認**
   - サービスアカウント `todo33@flowing-tooling-469212-n9.iam.gserviceaccount.com` が編集者として追加されているか

3. **Google APIが有効か確認**
   - Google Sheets API
   - Google Drive API

---

## 🎉 完了！

これでTodoリストアプリが世界中からアクセス可能になりました！

公開URL例: `https://todo-list-app-xxxx.onrender.com`

友達やチームメンバーとURLを共有して使ってみてください！


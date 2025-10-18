import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
import os
import json

class SheetsHandler:
    """Googleスプレッドシート連携クラス"""
    
    def __init__(self):
        """初期化"""
        # Google Sheets APIのスコープ
        self.scopes = [
            'https://www.googleapis.com/auth/spreadsheets',
            'https://www.googleapis.com/auth/drive'
        ]
        
        # 認証情報の取得
        self.credentials = self._get_credentials()
        self.client = gspread.authorize(self.credentials)
        
        # スプレッドシートの取得または作成
        self.spreadsheet_id = os.environ.get('SPREADSHEET_ID')
        if self.spreadsheet_id:
            self.sheet = self.client.open_by_key(self.spreadsheet_id).sheet1
        else:
            # 環境変数がない場合は、スプレッドシート名で取得を試みる
            try:
                self.sheet = self.client.open('TodoリストApp').sheet1
            except gspread.SpreadsheetNotFound:
                # 存在しない場合は新規作成
                spreadsheet = self.client.create('TodoリストApp')
                self.sheet = spreadsheet.sheet1
                # 共有設定（誰でもアクセス可能にする場合）
                spreadsheet.share('', perm_type='anyone', role='writer')
        
        # ヘッダーの設定
        self._setup_headers()
    
    def _get_credentials(self):
        """認証情報を取得"""
        # 環境変数からJSON文字列を取得
        creds_json = os.environ.get('GOOGLE_CREDENTIALS_JSON')
        
        if creds_json:
            # JSON文字列から認証情報を作成
            creds_dict = json.loads(creds_json)
            credentials = Credentials.from_service_account_info(
                creds_dict,
                scopes=self.scopes
            )
        else:
            # JSONファイルから認証情報を作成
            creds_file = os.environ.get('GOOGLE_CREDENTIALS_FILE', 'credentials.json')
            credentials = Credentials.from_service_account_file(
                creds_file,
                scopes=self.scopes
            )
        
        return credentials
    
    def _setup_headers(self):
        """ヘッダー行の設定"""
        try:
            # 1行目がヘッダーかチェック
            first_row = self.sheet.row_values(1)
            if not first_row or first_row[0] != 'ID':
                # ヘッダーを設定
                headers = ['ID', 'タイトル', '内容', '期日', '完了', '作成日時', '更新日時']
                self.sheet.insert_row(headers, 1)
        except Exception:
            # シートが空の場合
            headers = ['ID', 'タイトル', '内容', '期日', '完了', '作成日時', '更新日時']
            self.sheet.insert_row(headers, 1)
    
    def get_all_todos(self):
        """すべてのTodoを取得"""
        try:
            records = self.sheet.get_all_records()
            todos = []
            for record in records:
                todos.append({
                    'id': record.get('ID'),
                    'title': record.get('タイトル', ''),
                    'content': record.get('内容', ''),
                    'due_date': record.get('期日', ''),
                    'completed': record.get('完了', '') == 'TRUE' or record.get('完了', '') == True,
                    'created_at': record.get('作成日時', ''),
                    'updated_at': record.get('更新日時', '')
                })
            return todos
        except Exception as e:
            print(f"Error getting todos: {e}")
            return []
    
    def get_todo(self, todo_id):
        """特定のTodoを取得"""
        todos = self.get_all_todos()
        for todo in todos:
            if todo['id'] == todo_id:
                return todo
        return None
    
    def add_todo(self, title, content, due_date):
        """新しいTodoを追加"""
        # 新しいIDを生成（既存の最大ID + 1）
        todos = self.get_all_todos()
        new_id = max([todo['id'] for todo in todos], default=0) + 1
        
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # 新しい行を追加
        new_row = [
            new_id,
            title,
            content,
            due_date,
            'FALSE',  # 完了フラグ
            now,      # 作成日時
            now       # 更新日時
        ]
        
        self.sheet.append_row(new_row)
        return new_id
    
    def update_todo(self, todo_id, title, content, due_date):
        """Todoを更新"""
        # 該当する行を探す
        cell = self.sheet.find(str(todo_id))
        if cell:
            row_num = cell.row
            now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            # 完了フラグは保持
            completed = self.sheet.cell(row_num, 5).value
            
            # 行を更新
            self.sheet.update(f'A{row_num}:G{row_num}', [[
                todo_id,
                title,
                content,
                due_date,
                completed,
                self.sheet.cell(row_num, 6).value,  # 作成日時は保持
                now  # 更新日時のみ更新
            ]])
            return True
        return False
    
    def delete_todo(self, todo_id):
        """Todoを削除"""
        cell = self.sheet.find(str(todo_id))
        if cell:
            self.sheet.delete_rows(cell.row)
            return True
        return False
    
    def toggle_complete(self, todo_id):
        """完了状態を切り替え"""
        cell = self.sheet.find(str(todo_id))
        if cell:
            row_num = cell.row
            current_status = self.sheet.cell(row_num, 5).value
            new_status = 'FALSE' if current_status == 'TRUE' else 'TRUE'
            
            now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            # 完了フラグと更新日時を更新
            self.sheet.update(f'E{row_num}:G{row_num}', [[
                new_status,
                self.sheet.cell(row_num, 6).value,  # 作成日時は保持
                now  # 更新日時を更新
            ]])
            return True
        return False


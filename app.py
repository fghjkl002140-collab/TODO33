from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
import os
from sheets_handler import SheetsHandler

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Googleスプレッドシート連携の初期化
sheets = SheetsHandler()

@app.route('/')
def index():
    """Todoリスト一覧ページ"""
    try:
        todos = sheets.get_all_todos()
        return render_template('index.html', todos=todos)
    except Exception as e:
        flash(f'エラーが発生しました: {str(e)}', 'error')
        return render_template('index.html', todos=[])

@app.route('/add', methods=['GET', 'POST'])
def add_todo():
    """Todo追加ページ"""
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        due_date = request.form.get('due_date', '').strip()
        
        if not title:
            flash('タイトルは必須です', 'error')
            return render_template('add.html')
        
        try:
            sheets.add_todo(title, content, due_date)
            flash('Todoを追加しました', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'追加に失敗しました: {str(e)}', 'error')
            return render_template('add.html')
    
    return render_template('add.html')

@app.route('/edit/<int:todo_id>', methods=['GET', 'POST'])
def edit_todo(todo_id):
    """Todo編集ページ"""
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        due_date = request.form.get('due_date', '').strip()
        
        if not title:
            flash('タイトルは必須です', 'error')
            todo = sheets.get_todo(todo_id)
            return render_template('edit.html', todo=todo)
        
        try:
            sheets.update_todo(todo_id, title, content, due_date)
            flash('Todoを更新しました', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'更新に失敗しました: {str(e)}', 'error')
            todo = sheets.get_todo(todo_id)
            return render_template('edit.html', todo=todo)
    
    try:
        todo = sheets.get_todo(todo_id)
        if todo is None:
            flash('Todoが見つかりません', 'error')
            return redirect(url_for('index'))
        return render_template('edit.html', todo=todo)
    except Exception as e:
        flash(f'エラーが発生しました: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/delete/<int:todo_id>', methods=['POST'])
def delete_todo(todo_id):
    """Todo削除"""
    try:
        sheets.delete_todo(todo_id)
        flash('Todoを削除しました', 'success')
    except Exception as e:
        flash(f'削除に失敗しました: {str(e)}', 'error')
    
    return redirect(url_for('index'))

@app.route('/complete/<int:todo_id>', methods=['POST'])
def complete_todo(todo_id):
    """Todo完了切り替え"""
    try:
        sheets.toggle_complete(todo_id)
        flash('Todoのステータスを更新しました', 'success')
    except Exception as e:
        flash(f'更新に失敗しました: {str(e)}', 'error')
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)



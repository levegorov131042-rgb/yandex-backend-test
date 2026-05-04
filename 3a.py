from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB_NAME = 'tasks.db'


# Создаем таблицу при запуске, если её нет
def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT)')


@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.json
    title = data.get('title')
    if not title:
        return jsonify({"error": "Title is required"}), 400

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO tasks (title) VALUES (?)', (title,))
        task_id = cursor.lastrowid
    return jsonify({"id": task_id, "title": title}), 201


@app.route('/tasks', methods=['GET'])
def get_tasks():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT id, title FROM tasks')
        tasks = [{"id": row[0], "title": row[1]} for row in cursor.fetchall()]
    return jsonify(tasks)


@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        if cursor.rowcount == 0:
            return jsonify({"error": "Task not found"}), 404
    return '', 204


if __name__ == '__main__':
    init_db()
    app.run(debug=True)

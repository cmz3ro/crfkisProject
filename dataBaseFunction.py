from flask import Flask, request, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_NAME = 'users.db'


# Создаем базу и таблицу при запуске
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            lastname TEXT NOT NULL,
            surname TEXT NOT NULL,            
            phone TEXT NOT NULL,
            email TEXT,
            address TEXT,
            room TEXT
        )
    ''')
    conn.commit()
    conn.close()





# Вспомогательная функция для работы с БД
def db_query(query, args=(), fetch=False):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, args)

    if fetch:
        result = cursor.fetchall()
    else:
        result = cursor.lastrowid

    conn.commit()
    conn.close()
    return result


# CREATE - Добавить пользователя
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    try:
        user_id = db_query(
            "INSERT INTO users (name,lastname, surname, phone, email, address, room ) VALUES (?, ?)",
            (data['name'], data['email'])
        )
        return jsonify({'id': user_id, 'name': data['name'], 'email': data['email']}), 201
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Email уже существует'}), 400


# READ - Получить всех пользователей
@app.route('/users', methods=['GET'])
def get_users():
    users = db_query("SELECT * FROM users", fetch=True)
    users_list = [{'id': row[0], 'name': row[1], 'email': row[2]} for row in users]
    return jsonify(users_list)


# READ - Получить одного пользователя
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    users = db_query("SELECT * FROM users WHERE id = ?", (user_id,), fetch=True)
    if users:
        user = users[0]
        return jsonify({'id': user[0], 'name': user[1], 'email': user[2]})
    return jsonify({'error': 'Пользователь не найден'}), 404


# UPDATE - Обновить пользователя
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    try:
        db_query(
            "UPDATE users SET name = ?, email = ? WHERE id = ?",
            (data['name'], data['email'], user_id)
        )
        return jsonify({'id': user_id, 'name': data['name'], 'email': data['email']})
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Email уже существует'}), 400


# DELETE - Удалить пользователя
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    db_query("DELETE FROM users WHERE id = ?", (user_id,))
    return jsonify({'message': 'Пользователь удален'})


# Главная страница
@app.route('/')
def home():
    return '''
    <h1>Простой CRUD для пользователей</h1>
    <p>Используйте следующие endpoints:</p>
    <ul>
        <li>GET /users - получить всех пользователей</li>
        <li>POST /users - создать пользователя (JSON: name, email)</li>
        <li>GET /users/1 - получить пользователя по ID</li>
        <li>PUT /users/1 - обновить пользователя</li>
        <li>DELETE /users/1 - удалить пользователя</li>
    </ul>
    '''



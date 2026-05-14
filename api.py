import sqlite3
from flask import Flask, request

app = Flask(__name__)

@app.route('/user', methods=['GET'])
def get_user():
    """
    Endpoint vulnerável a SQL Injection
    """
    user_id = request.args.get('id')
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    query = "SELECT * FROM users WHERE id = ?"
    
    cursor.execute(query, (user_id,))
    result = cursor.fetchone()
    
    conn.close()
    
    return {
        'id': result[0],
        'name': result[1],
        'email': result[2]
    }

@app.route('/search', methods=['POST'])
def search_users():
    """
    Outro endpoint vulnerável a SQL Injection
    """
    search_term = request.json.get('search')
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    query = "SELECT * FROM users WHERE name LIKE ?"
    
    cursor.execute(query, (f"%{search_term}%",))
    results = cursor.fetchall()
    
    conn.close()
    
    return [{'id': r[0], 'name': r[1], 'email': r[2]} for r in results]

if __name__ == '__main__':
    app.run(debug=True)

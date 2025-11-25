import sqlite3
import hashlib
import os

DB_NAME = "finance.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')
    
    # Create Transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            user_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Check if admin exists, if not create default admin
    cursor.execute('SELECT * FROM users WHERE role = ?', ('ADMIN',))
    admin = cursor.fetchone()
    
    if not admin:
        # Default Admin: admin / admin123
        admin_pass = hash_password("admin123")
        cursor.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', 
                       ('admin', admin_pass, 'ADMIN'))
        print("Default Admin created: admin / admin123")
        
    conn.commit()
    conn.close()

def authenticate_user(username, password):
    conn = get_db_connection()
    cursor = conn.cursor()
    hashed_pw = hash_password(password)
    cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, hashed_pw))
    user = cursor.fetchone()
    conn.close()
    return user

def add_transaction(type, amount, description, user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO transactions (type, amount, description, user_id) VALUES (?, ?, ?, ?)',
                   (type, amount, description, user_id))
    conn.commit()
    conn.close()

def get_balance():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(CASE WHEN type='ENTREE' THEN amount ELSE -amount END) as balance FROM transactions")
    result = cursor.fetchone()
    conn.close()
    return result['balance'] if result['balance'] is not None else 0.0

def get_total_entries():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) as total FROM transactions WHERE type='ENTREE'")
    result = cursor.fetchone()
    conn.close()
    return result['total'] if result['total'] is not None else 0.0

def get_total_exits():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) as total FROM transactions WHERE type='SORTIE'")
    result = cursor.fetchone()
    conn.close()
    return result['total'] if result['total'] is not None else 0.0

def get_transactions():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT t.id, t.date, t.type, t.amount, t.description, u.username 
        FROM transactions t 
        LEFT JOIN users u ON t.user_id = u.id 
        ORDER BY t.date DESC
    ''')
    transactions = cursor.fetchall()
    conn.close()
    return transactions

def add_user(username, password, role):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        hashed_pw = hash_password(password)
        cursor.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', (username, hashed_pw, role))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False

def delete_user(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()

def get_users():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, username, role FROM users')
    users = cursor.fetchall()
    conn.close()
    return users

if __name__ == "__main__":
    init_db()

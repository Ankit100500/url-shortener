import sqlite3
import random
import string
from datetime import datetime, timedelta

DB_NAME = 'urls.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_code TEXT UNIQUE NOT NULL,
            long_url TEXT NOT NULL,
            clicks INTEGER DEFAULT 0,
            one_time INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            expires_at TIMESTAMP NOT NULL
        )
    ''')
    try:
        cursor.execute('ALTER TABLE urls ADD COLUMN one_time INTEGER DEFAULT 0')
    except:
        pass
    try:
        cursor.execute('ALTER TABLE urls ADD COLUMN expires_at TIMESTAMP')
        expiry = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('UPDATE urls SET expires_at = ? WHERE expires_at IS NULL', (expiry,))
    except:
        pass
    conn.commit()
    conn.close()

def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

def save_url(long_url, custom_code=None, one_time=False):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # One-time links expire after 1 use (we set 7 days but delete after first click)
    expires_at = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d %H:%M:%S')

    if custom_code:
        cursor.execute('SELECT id FROM urls WHERE short_code = ?', (custom_code,))
        if cursor.fetchone():
            conn.close()
            return None, 'This custom alias is already taken. Try another one.'
        code = custom_code
    else:
        while True:
            code = generate_code()
            cursor.execute('SELECT id FROM urls WHERE short_code = ?', (code,))
            if not cursor.fetchone():
                break

    cursor.execute(
        'INSERT INTO urls (short_code, long_url, one_time, expires_at) VALUES (?, ?, ?, ?)',
        (code, long_url, 1 if one_time else 0, expires_at)
    )
    conn.commit()
    conn.close()
    return code, None

def get_url(short_code):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT long_url, expires_at, one_time FROM urls WHERE short_code = ?', (short_code,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None, 'not_found'
    long_url, expires_at, one_time = row
    if expires_at and datetime.now() > datetime.strptime(expires_at, '%Y-%m-%d %H:%M:%S'):
        return None, 'expired'
    return long_url, 'one_time' if one_time else None

def use_url(short_code, one_time):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('UPDATE urls SET clicks = clicks + 1 WHERE short_code = ?', (short_code,))
    if one_time:
        cursor.execute('DELETE FROM urls WHERE short_code = ?', (short_code,))
    conn.commit()
    conn.close()

def delete_url(short_code):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM urls WHERE short_code = ?', (short_code,))
    conn.commit()
    conn.close()

def get_all_urls():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT short_code, long_url, clicks, created_at, expires_at, one_time FROM urls ORDER BY created_at DESC')
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_analytics():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT short_code, long_url, clicks, created_at FROM urls ORDER BY clicks DESC')
    rows = cursor.fetchall()
    conn.close()
    return rows
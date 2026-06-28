import sqlite3
from datetime import datetime
import requests

def init_db():
    conn = sqlite3.connect('honeypot.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS attacks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip_address TEXT,
        username TEXT,
        password TEXT,
        timestamp TEXT,
        attack_type TEXT,
        country TEXT
    )''')
    conn.commit()
    conn.close()

def get_country(ip):
    try:
        if ip == "127.0.0.1":
            return "Local Machine"
        response = requests.get(f"http://ip-api.com/json/{ip}", timeout=3)
        data = response.json()
        return data.get('country', 'Unknown')
    except:
        return "Unknown"

def log_attack(ip, username, password, attack_type):
    country = get_country(ip)
    conn = sqlite3.connect('honeypot.db')
    c = conn.cursor()
    c.execute('''INSERT INTO attacks 
        (ip_address, username, password, timestamp, attack_type, country)
        VALUES (?, ?, ?, ?, ?, ?)''',
        (ip, username, password,
         datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
         attack_type, country))
    conn.commit()
    conn.close()

def get_all_attacks():
    conn = sqlite3.connect('honeypot.db')
    c = conn.cursor()
    c.execute('SELECT * FROM attacks ORDER BY id DESC')
    data = c.fetchall()
    conn.close()
    return data

init_db()
print("Database ready!")
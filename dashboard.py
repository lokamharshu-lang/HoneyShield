from flask import Flask, render_template, redirect
from database import get_all_attacks
import sqlite3

app = Flask(__name__)

def block_ip(ip):
    conn = sqlite3.connect('honeypot.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS blocked_ips 
                 (ip TEXT PRIMARY KEY)''')
    c.execute('INSERT OR IGNORE INTO blocked_ips VALUES (?)', (ip,))
    conn.commit()
    conn.close()

def get_blocked_ips():
    conn = sqlite3.connect('honeypot.db')
    c = conn.cursor()
    try:
        c.execute('SELECT ip FROM blocked_ips')
        data = [row[0] for row in c.fetchall()]
    except:
        data = []
    conn.close()
    return data

def unblock_ip(ip):
    conn = sqlite3.connect('honeypot.db')
    c = conn.cursor()
    try:
        c.execute('DELETE FROM blocked_ips WHERE ip = ?', (ip,))
        conn.commit()
    except:
        pass
    conn.close()

@app.route('/')
def home():
    attacks = get_all_attacks()
    total = len(attacks)
    ssh_count = len([a for a in attacks if a[5] == 'SSH'])
    http_count = len([a for a in attacks if a[5] == 'HTTP'])
    blocked_ips = get_blocked_ips()
    return render_template('dashboard.html',
                         attacks=attacks,
                         total=total,
                         ssh_count=ssh_count,
                         http_count=http_count,
                         blocked_ips=blocked_ips)

@app.route('/block/<ip>')
def block(ip):
    block_ip(ip)
    return redirect('/')

@app.route('/unblock/<ip>')
def unblock(ip):
    unblock_ip(ip)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
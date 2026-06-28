from flask import Flask, request, render_template_string
from database import log_attack
from datetime import datetime

http_app = Flask(__name__)

FAKE_LOGIN = '''
<!DOCTYPE html>
<html>
<head><title>Admin Login</title>
<style>
body{background:#1a1a2e;display:flex;justify-content:center;align-items:center;height:100vh;margin:0;font-family:Arial;}
.box{background:white;padding:40px;border-radius:10px;width:300px;text-align:center;}
h2{color:#333;margin-bottom:20px;}
input{width:100%;padding:10px;margin:8px 0;border:1px solid #ddd;border-radius:5px;box-sizing:border-box;}
button{width:100%;padding:10px;background:#e74c3c;color:white;border:none;border-radius:5px;cursor:pointer;font-size:16px;}
</style></head>
<body>
<div class="box">
<h2>🔒 Admin Panel</h2>
<input type="text" placeholder="Username" name="username">
<input type="password" placeholder="Password" name="password">
<button onclick="alert('Access Denied!')">Login</button>
</div>
</body>
</html>
'''

@http_app.route('/')
def home():
    ip = request.remote_addr
    print(f"[HTTP ALERT] Visitor: {ip}")
    log_attack(ip, "HTTP_VISITOR", "N/A", "HTTP")
    return render_template_string(FAKE_LOGIN)

@http_app.route('/login', methods=['POST'])
def login():
    ip = request.remote_addr
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    print(f"[HTTP LOG] IP: {ip} | User: {username} | Pass: {password}")
    log_attack(ip, username, password, "HTTP")
    return render_template_string(FAKE_LOGIN)

if __name__ == '__main__':
    print("[*] Fake HTTP server running on port 8080...")
    http_app.run(port=8080, debug=False)
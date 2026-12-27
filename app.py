import os
from flask import request, Response, redirect, render_template_string
from dashboard import app
from database import log_attack
from http_trap import FAKE_LOGIN

app.template_folder = '.'
PAGE = (FAKE_LOGIN
    .replace('<div class="box">', '<form class="box" method="post" action="/login">')
    .replace('</div>', '</form>')
    .replace(''' onclick="alert('Access Denied!')"''', ''))

def client_ip():
    return request.headers.get('X-Forwarded-For', request.remote_addr).split(',')[0].strip()

def protected(view):
    def wrapper(**kwargs):
        password = os.environ.get('DASH_PASSWORD')
        auth = request.authorization
        if not password or not auth or auth.password != password:
            return Response('Login required', 401, {'WWW-Authenticate': 'Basic realm="Dashboard"'})
        return view(**kwargs)
    return wrapper

def trap():
    log_attack(client_ip(), 'HTTP_VISITOR', 'N/A', 'HTTP')
    return render_template_string(PAGE)

@app.route('/login', methods=['POST'])
def login():
    log_attack(client_ip(), request.form.get('username', ''), request.form.get('password', ''), 'HTTP')
    return render_template_string(PAGE)

dashboard_view = app.view_functions['home']
app.view_functions['home'] = trap
app.add_url_rule('/dashboard', 'dashboard', protected(dashboard_view))

for name in ('block', 'unblock'):
    original = app.view_functions[name]
    def action(ip, original=original):
        original(ip=ip)
        return redirect('/dashboard')
    app.view_functions[name] = protected(action)

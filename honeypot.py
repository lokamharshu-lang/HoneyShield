import socket
import threading
from database import log_attack
from datetime import datetime

def handle_connection(conn, addr):
    ip = addr[0]
    print(f"[ALERT] New attacker connected: {ip}")
    try:
        conn.send(b"SSH-2.0-OpenSSH_7.4\r\n")
        conn.send(b"Login: ")
        username = conn.recv(1024).decode().strip()
        conn.send(b"Password: ")
        password = conn.recv(1024).decode().strip()
        print(f"[LOG] IP: {ip} | User: {username} | Pass: {password}")
        log_attack(ip, username, password, "SSH")
        conn.send(b"\r\nAccess Denied!\r\n")
    except:
        pass
    finally:
        conn.close()

def start_honeypot():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('0.0.0.0', 2223))
    server.listen(5)
    print("[*] HoneyShield is running on port 2222...")
    print("[*] Waiting for attackers...")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_connection, args=(conn, addr))
        thread.start()

start_honeypot()
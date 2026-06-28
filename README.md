# 🛡️ HoneyShield
## Honeypot Based Cyber Attack Detection and Monitoring System

## What is this project?
HoneyShield is a cybersecurity honeypot system that attracts hackers 
and records their activity in real time.

## Features
- Fake SSH Server Trap
- Fake HTTP Admin Login Page
- Real-time Attack Dashboard
- Country Detection
- Block/Unblock IP Feature
- Auto Refresh Dashboard

## How to run
1. Install requirements: pip install flask paramiko requests
2. Run honeypot: python honeypot.py
3. Run HTTP trap: python http_trap.py
4. Run dashboard: python dashboard.py
5. Open browser: http://127.0.0.1:5000

## Technologies Used
- Python
- Flask
- SQLite
- HTML/CSS

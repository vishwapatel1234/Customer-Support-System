@echo off
cd /d "D:\Trentiums\customer support device\backend"
"D:\Trentiums\customer support device\venv\Scripts\python.exe" -u -m uvicorn main:app --host 127.0.0.1 --port 8000

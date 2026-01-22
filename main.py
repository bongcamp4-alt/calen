
from flask import Flask, render_template, request, jsonify
import json
import os
import webbrowser
from threading import Timer

app = Flask(__name__, template_folder='.')
DATA_FILE = 'schedules.json'

# 데이터 파일 초기화
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump([], f)

def load_data():
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/schedules', methods=['GET'])
def get_schedules():
    return jsonify(load_data())

@app.route('/api/schedules', methods=['POST'])
def update_schedules():
    data = request.json
    save_data(data)
    return jsonify({"status": "success"})

def open_browser():
    webbrowser.open_new('http://127.0.0.1:5000/')

if __name__ == '__main__':
    # 서버 시작 1초 후 브라우저 오픈
    Timer(1, open_browser).start()
    app.run(port=5000)

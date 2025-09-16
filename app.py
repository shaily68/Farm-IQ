# app.py
from flask import Flask, request, jsonify, render_template
import os
import joblib
import sqlite3
from datetime import datetime

BASE = os.path.dirname(__file__)
MODEL_FILE = os.path.join(BASE, "..", "models", "crop_model.joblib")
if not os.path.exists(MODEL_FILE):
    raise FileNotFoundError("Model not found. Run train_model.py first to create models/crop_model.joblib")

model = joblib.load(MODEL_FILE)

app = Flask(__name__, template_folder=os.path.join(BASE, "..", "frontend", "templates"), static_folder=os.path.join(BASE, "..", "frontend", "static"))
DB = os.path.join(BASE, "..", "data", "sensor_data.db")

# Setup simple SQLite to store sensor readings
def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS sensors (id INTEGER PRIMARY KEY, ts TEXT, moisture REAL, temperature REAL, humidity REAL, ph REAL)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    payload = request.json
    try:
        features = [
            float(payload['N']), float(payload['P']), float(payload['K']),
            float(payload['temperature']), float(payload['humidity']),
            float(payload['ph']), float(payload['rainfall'])
        ]
    except Exception as e:
        return jsonify({'error': 'Invalid input', 'details': str(e)}), 400

    pred = model.predict([features])[0]
    return jsonify({'recommended_crop': pred})

@app.route('/sensor', methods=['POST'])
def sensor():
    # Accepts sensor-like data and stores it
    data = request.json
    moisture = float(data.get('moisture', 0))
    temperature = float(data.get('temperature', 0))
    humidity = float(data.get('humidity', 0))
    ph = float(data.get('ph', 6.5))
    ts = datetime.utcnow().isoformat()

    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('INSERT INTO sensors (ts, moisture, temperature, humidity, ph) VALUES (?,?,?,?,?)', (ts, moisture, temperature, humidity, ph))
    conn.commit()
    conn.close()

    # basic alert rule example
    alert = None
    if moisture < 30:
        alert = 'Irrigation recommended: soil moisture low'

    return jsonify({'status': 'ok', 'alert': alert})

@app.route('/sensor/latest', methods=['GET'])
def latest_sensor():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('SELECT ts, moisture, temperature, humidity, ph FROM sensors ORDER BY id DESC LIMIT 1')
    row = c.fetchone()
    conn.close()
    if row:
        return jsonify({'ts': row[0], 'moisture': row[1], 'temperature': row[2], 'humidity': row[3], 'ph': row[4]})
    return jsonify({}), 204

if __name__ == "__main__":
    app.run(debug=True)
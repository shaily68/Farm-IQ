# simulate_sensor.py
import time
import requests
import pandas as pd
import os
import numpy as np

SERVER = 'http://127.0.0.1:5000'
csv = os.path.join(os.path.dirname(__file__), '..', 'data', 'sensor_simulated.csv')

# Always regenerate fresh simulated sensor data
os.makedirs(os.path.dirname(csv), exist_ok=True)
rows = []
np.random.seed(0)  # fix random seed for reproducibility
for i in range(200):
    moisture = round(np.random.uniform(10, 80), 2)
    temp = round(np.random.uniform(10, 35), 2)
    hum = round(np.random.uniform(20, 95), 2)
    ph = round(np.random.uniform(5.0, 7.5), 2)
    rows.append([moisture, temp, hum, ph])
df = pd.DataFrame(rows, columns=['moisture', 'temperature', 'humidity', 'ph'])
df.to_csv(csv, index=False)

print('Sending simulated sensor data to', SERVER)

# Stream each row as sensor input
for i, row in df.iterrows():
    payload = row.to_dict()
    try:
        r = requests.post(SERVER + '/sensor', json=payload, timeout=3)
        print(i, r.status_code, r.json())
    except Exception as e:
        print('Error:', e)
    time.sleep(1)  # 1 second interval like real IoT device
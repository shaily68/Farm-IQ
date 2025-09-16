# train_model.py
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data")
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models")
os.makedirs(MODEL_PATH, exist_ok=True)

# Try to load dataset; if missing, create synthetic one
csv_file = os.path.join(DATA_PATH, "crop_recommendation.csv")
if not os.path.exists(csv_file):
    print("No dataset found — creating synthetic dataset at data/crop_recommendation.csv")
    os.makedirs(DATA_PATH, exist_ok=True)
    crops = ["rice", "wheat", "maize", "sugarcane", "cotton"]
    rows = []
    np.random.seed(42)
    for _ in range(500):
        N = np.random.randint(0, 141)
        P = np.random.randint(5, 141)
        K = np.random.randint(5, 141)
        temp = round(np.random.uniform(10, 35), 2)
        hum = round(np.random.uniform(20, 95), 2)
        ph = round(np.random.uniform(4, 8), 2)
        rain = round(np.random.uniform(0, 300), 2)
        label = np.random.choice(crops)
        rows.append([N, P, K, temp, hum, ph, rain, label])
    df = pd.DataFrame(rows, columns=["N","P","K","temperature","humidity","ph","rainfall","label"])
    df.to_csv(csv_file, index=False)

# Load
print("Loading dataset:", csv_file)
df = pd.read_csv(csv_file)
X = df[["N","P","K","temperature","humidity","ph","rainfall"]]
y = df["label"]

# Train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Eval
pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))
print(classification_report(y_test, pred))

# Save
joblib.dump(model, os.path.join(MODEL_PATH, "crop_model.joblib"))
print("Model saved to models/crop_model.joblib")
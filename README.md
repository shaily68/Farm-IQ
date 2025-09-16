# AI + IoT Agriculture (Simulation)

1. Create a virtual environment:
   python -m venv venv
   source venv/bin/activate   (Linux/Mac)
   venv\Scripts\activate    (Windows)

2. Install requirements:
   pip install -r requirements.txt

3. Train model (creates models/crop_model.joblib and sample dataset if missing):
   python backend/train_model.py

4. Run Flask server:
   cd backend
   python app.py

5. In another terminal run the sensor simulator:
   python backend/simulate_sensor.py

6. Open browser: http://127.0.0.1:5000

7. (Optional) Use POST /predict to get recommended crop. Example using curl:
   curl -X POST http://127.0.0.1:5000/predict -H "Content-Type: application/json" -d '{"N":90,"P":42,"K":43,"temperature":20.87,"humidity":82.0,"ph":6.5,"rainfall":200}'
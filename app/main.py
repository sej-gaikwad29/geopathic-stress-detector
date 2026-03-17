from fastapi import FastAPI
import joblib
import numpy as np
import os

app = FastAPI()

# Load the trained model
model_path = os.path.join(os.getcwd(), "stress_model.pkl")
model = joblib.load(model_path)

@app.get("/")
def home():
    return {"message": "Geopathic Stress Detection API"}

@app.post("/predict")
def predict(temperature: float, magnetic_field: float, soil_vibration: float):
    data = np.array([[temperature, magnetic_field, soil_vibration]])
    prediction = model.predict(data)
    
    if prediction[0] == -1:
        result = "Geopathic Stress Zone Detected"
    else:
        result = "Normal Zone"
    
    return {
        "temperature": temperature,
        "magnetic_field": magnetic_field,
        "soil_vibration": soil_vibration,
        "prediction": result
    }
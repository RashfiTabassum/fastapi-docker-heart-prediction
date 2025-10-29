# app/main.py
from fastapi import FastAPI
from app.schemas import HeartData
import joblib
import pandas as pd
import os

# Load trained model
model_path = os.path.join("model", "heart_model.joblib")
model = joblib.load(model_path)

# Feature list
FEATURES = [
    "age", "sex", "cp", "trestbps", "chol", "fbs", 
    "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal"
]

# Create FastAPI app
app = FastAPI(title="Heart Disease Prediction API")

# Health check
@app.get("/health")
def health():
    return {"status": "OK"}

# Info endpoint
@app.get("/info")
def info():
    return {
        "model_type": "Random Forest Classifier",
        "features": FEATURES
    }

# Predict endpoint
@app.post("/predict")
def predict(data: HeartData):
    # Convert input to DataFrame
    df = pd.DataFrame([data.dict()])

    # Prediction
    prediction = model.predict(df)[0]
    heart_disease = True if prediction == 1 else False

    return {
        "heart_disease": heart_disease
    }

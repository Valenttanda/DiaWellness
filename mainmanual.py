from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from preprocessor import DiabetesPreprocessor
from tensorflow.keras.models import load_model
import numpy as np
import requests
import joblib

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static HTML
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def root():
    return FileResponse("static/index.html")

try:
    model = load_model("models/model.h5")
    preprocessor: DiabetesPreprocessor = joblib.load("preprocessor.pkl")
    print("✅ Model and preprocessor loaded successfully")
except Exception as e:
    print("❌ Failed to load model:", e)
    model = None


class InputData(BaseModel):
    age: float
    bmi: float
    blood_glucose_level: float
    gender: str
    smoking_history: str
    HbA1c_level: float

@app.get("/ping")
def ping():
    print("✅ Ping received")
    return {"message": "pong"}

@app.post("/predict")
def predict(data: InputData):
    try:
        print("📥 Request received:", data.dict())

        if model is None:
            raise ValueError("Model not loaded.")

        processed = preprocessor.process(
            gender=data.gender,
            smoke=data.smoking_history,
            age=data.age,
            bmi=data.bmi,
            HbA1c=data.HbA1c_level,
            glucose=data.blood_glucose_level
        )

        arr = np.array([processed])
        print("📐 Model input shape:", arr.shape)

        prediction = model.predict(arr, verbose=0)
        print("🔮 Raw prediction:", prediction)

        score = float(prediction[0][0])
        label = "Diabetes" if score >= 0.5 else "Tidak Diabetes"
        print("🏷 Label:", label, "| 🔢 Score:", score)

        return {
            "prediction_result": label,
            "score": score
        }

    except Exception as e:
        print("❌ ERROR in /predict:", str(e))
        return {"error": str(e)}
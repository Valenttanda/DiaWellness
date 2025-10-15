import streamlit as st
import numpy as np
import joblib
from tensorflow.keras.models import load_model
from preprocessor import DiabetesPreprocessor

# Load preprocessor dan model
preprocessor: DiabetesPreprocessor = joblib.load("preprocessor.pkl")
model = load_model("model.h5")

st.title("Prediksi Diabetes")

# Input dari pengguna
gender = st.selectbox("Jenis Kelamin", ["Male", "Female"])
smoking = st.selectbox("Riwayat Merokok", ["Yes", "No", "Unknown"])
age = st.number_input("Usia", min_value=1.0)
bmi = st.number_input("BMI", min_value=0.0)
glucose = st.number_input("Blood Glucose Level", min_value=0.0)
hba1c = st.number_input("HbA1c Level", min_value=0.0)

# Tombol prediksi
if st.button("Prediksi"):
    try:
        # Preprocessing input
        processed = preprocessor.process(
            gender=gender,
            smoke=smoking,
            age=age,
            bmi=bmi,
            HbA1c=hba1c,
            glucose=glucose
        )

        # Prediksi langsung pakai model
        prediction = model.predict(np.array([processed]))  # bentuknya 2D array
        score = prediction[0][0]  # Ambil skor prediksi

        # Interpretasi hasil
        label = "Diabetes" if score >= 0.5 else "Tidak Diabetes"
        st.success(f"Hasil: {label} (score: {score:.2f})")

    except Exception as e:
        st.error(f"Terjadi kesalahan saat memproses: {e}")
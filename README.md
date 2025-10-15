# 💉 DiaWellness: End-to-End Diabetes Prediction System

## 📘 Overview
DiaWellness is an end-to-end machine learning system designed to predict diabetes risk based on users’ health records.  
The project demonstrates the complete ML lifecycle — from data preprocessing and model training to deployment via FastAPI and Docker.

## 📊 Dataset
- **Source:** Diabetes Prediction Dataset [Kaggle]()  
- **Features:** 9 health indicators (Age, BMI, HbA1c, Glucose, Blood Pressure, etc.)  
- **Samples:** 1000+ health records  

## ⚙️ Workflow
1. **Data Preprocessing**
   - Outlier removal using IQR and Z-Score methods  
   - Log transformation, binning, one-hot encoding, and normalization
   - ADASYN oversampling to handle class imbalance  
2. **Model Development**
   - Built and optimized a TensorFlow **Logistic Regression** and **ANN model**
   - Hyperparameter tuning using **Optuna**
3. **Evaluation** (After tuning)
   | Model | Accuracy | AUC Score |
   | ----- | -------- | --------- |
   | Logistic Regression | 89% | 0.95 |
   | ANN | 89% | 0.97 |
5. **Deployment**
   - Model exported as **TensorFlow SavedModel**
   - RESTful API built using **FastAPI**
   - Containerized using **Docker** for consistent deployment

## 🧰 Tech Stack
Python · TensorFlow · Scikit-Learn · FastAPI · Docker · Optuna · Pandas · NumPy

## 🚀 How to Run
```bash
# Clone the repository
git clone https://github.com/valeriantq/DiaWellness.git
cd DiaWellness

# Install dependencies
pip install -r requirements.txt

# Run the API
uvicorn main:app --reload
```

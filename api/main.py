from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib


app = FastAPI()


# Load trained model and preprocessor
model = joblib.load("../models/random_forest_churn_model.pkl")
preprocessor = joblib.load("../models/preprocessor.pkl")


class CustomerData(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float


@app.get("/")
def home():
    return {
        "message": "Customer Churn Prediction API is running"
    }


@app.post("/predict")
def predict(customer: CustomerData):

    data = pd.DataFrame([customer.model_dump()])

    processed_data = preprocessor.transform(data)

    probability = model.predict_proba(processed_data)[0][1]

    prediction = int(probability >= 0.50)

    if prediction == 1:
       result = "Churn"
    else:
       result = "No Churn"


    if probability < 0.30:
       risk_level = "Low"
    elif probability < 0.60:
       risk_level = "Medium"
    else:
       risk_level = "High"


    return {
    "churn_probability": round(float(probability), 4),
    "prediction": result,
    "risk_level": risk_level
}
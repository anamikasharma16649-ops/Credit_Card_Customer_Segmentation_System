from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import pandas as pd

app = FastAPI(title="Credit Card Customer Segmentation System")

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

class CustomerData(BaseModel):
    BALANCE: float
    BALANCE_FREQUENCY: float
    PURCHASES: float
    ONEOFF_PURCHASES: float
    INSTALLMENTS_PURCHASES: float
    CASH_ADVANCE: float
    PURCHASES_FREQUENCY: float
    ONEOFF_PURCHASES_FREQUENCY: float
    PURCHASES_INSTALLMENTS_FREQUENCY: float
    CASH_ADVANCE_FREQUENCY: float
    CASH_ADVANCE_TRX: int
    PURCHASES_TRX: int
    CREDIT_LIMIT: float
    PAYMENTS: float
    MINIMUM_PAYMENTS: float
    PRC_FULL_PAYMENT: float
    TENURE: int

@app.get("/")
def read_root():
    return {"message": "Welcome to the Credit Card Customer Segmentation System API!"}


@app.post("/predict")
def predict(customer_data: CustomerData):
    
    data = pd.DataFrame([customer_data.dict()])
    
    prediction = model.predict(data)
    return {
        "prediction": int(prediction[0])
    }

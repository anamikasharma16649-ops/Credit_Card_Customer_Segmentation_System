from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Credit Card Customer Segmentation System")

app.mount("/static", StaticFiles(directory="static"), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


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
def home():
    return FileResponse("index.html")

@app.post("/predict")
def predict(customer_data: CustomerData):
    
    data = pd.DataFrame([{
        "BALANCE": customer_data.BALANCE,
        "BALANCE_FREQUENCY": customer_data.BALANCE_FREQUENCY,
        "PURCHASES": customer_data.PURCHASES,
        "ONEOFF_PURCHASES": customer_data.ONEOFF_PURCHASES,
        "INSTALLMENTS_PURCHASES": customer_data.INSTALLMENTS_PURCHASES,
        "CASH_ADVANCE": customer_data.CASH_ADVANCE,
        "PURCHASES_FREQUENCY": customer_data.PURCHASES_FREQUENCY,
        "ONEOFF_PURCHASES_FREQUENCY": customer_data.ONEOFF_PURCHASES_FREQUENCY,
        "PURCHASES_INSTALLMENTS_FREQUENCY": customer_data.PURCHASES_INSTALLMENTS_FREQUENCY,
        "CASH_ADVANCE_FREQUENCY": customer_data.CASH_ADVANCE_FREQUENCY,
        "CASH_ADVANCE_TRX": customer_data.CASH_ADVANCE_TRX,
        "PURCHASES_TRX": customer_data.PURCHASES_TRX,
        "CREDIT_LIMIT": customer_data.CREDIT_LIMIT,
        "PAYMENTS": customer_data.PAYMENTS,
        "MINIMUM_PAYMENTS": customer_data.MINIMUM_PAYMENTS,
        "PRC_FULL_PAYMENT": customer_data.PRC_FULL_PAYMENT,
        "TENURE": customer_data.TENURE
    }])
    
    prediction = model.predict(data)
    return {
        "prediction": int(prediction[0])
    }

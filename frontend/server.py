import os
import mysql.connector
import pandas as pd
import pickle
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Literal
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
FRONTEND = Path(__file__).resolve().parent
SAVED_DIR = PROJECT_DIR / "training" / "saved_models"

with open(SAVED_DIR / "customer_churn_model.pkl", "rb") as f:
    model_data = pickle.load(f)

with open(SAVED_DIR / "encoder.pkl", "rb") as f:
    encoder = pickle.load(f)

app = FastAPI()

class Customer(BaseModel):
  CreditScore: int
  Geography: Literal['France', 'Spain', 'Germany']
  Gender: Literal['Female', 'Male']
  Age: int
  Tenure: int
  Balance: float
  NumOfProducts: int
  HasCrCard: Literal[0, 1]
  IsActiveMember: Literal[0, 1]
  EstimatedSalary: float


def predict_churn(df):
  input_data = df[model_data['features_name']].copy()

  for column, le in encoder.items():
    input_data[column] = le.transform(input_data[column])

  return model_data['model_name'].predict(input_data.astype(float))

@app.get('/')
def home():
    return FileResponse(FRONTEND / 'index.html')

@app.get('/style.css')
def style():
    return FileResponse(FRONTEND / 'style.css')

@app.get('/scripts.js')
def scripts():
    return FileResponse(FRONTEND / 'scripts.js')

@app.post('/predict')
def predict(customer: Customer):
  df = pd.DataFrame([customer.model_dump()])
  result = predict_churn(df)[0]

  return {'prediction': 'Exited' if result == 1 else 'Not Exited'}


@app.get('/predict_new')
def predict_new():
  conn = mysql.connector.connect(host='localhost', user='root', password=os.environ['DB_PASSWORD'], database='Churn_db')
  cursor = conn.cursor(dictionary=True)
  cursor.execute('SELECT * FROM JoinData_vw')
  df = pd.DataFrame(cursor.fetchall())
  conn.close()

  if df.empty:
    return {'message': 'No new customers found'}

  df['Prediction'] = ['Exited' if p == 1 else 'Not Exited' for p in predict_churn(df)]

  return df[['CustomerId', 'Surname', 'Prediction']].to_dict(orient='records')

import os
import sys
from pathlib import Path
from typing import Literal

import mysql.connector
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

FRONTEND = Path(__file__).resolve().parent
sys.path.append(str(FRONTEND.parent / 'training'))

from train import load_model, predict_churn

model_data, encoders = load_model()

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

def label(prediction):
  return 'Exited' if prediction == 1 else 'Not Exited'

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
  predictions, probabilities = predict_churn(df, model_data, encoders)

  return {'prediction': label(predictions[0]), 'probability': float(probabilities[0])}

@app.get('/predict_new')
def predict_new():
  conn = mysql.connector.connect(host='localhost', user='root', password=os.environ['DB_PASSWORD'], database='Churn_db')
  cursor = conn.cursor(dictionary=True)
  cursor.execute('SELECT * FROM JoinData_vw')
  df = pd.DataFrame(cursor.fetchall())
  conn.close()

  if df.empty:
    return {'message': 'No new customers found'}

  predictions, probabilities = predict_churn(df, model_data, encoders)
  df['Prediction'] = [label(p) for p in predictions]
  df['Probability'] = probabilities.astype(float)

  return df[['CustomerId', 'Surname', 'Prediction', 'Probability']].to_dict(orient='records')

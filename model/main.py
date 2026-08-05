from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
import json
import pandas as pd
from schema.userinput import UserInput
from schema.prediction_response import PredictionResponse
from predict import predict_output, model, MODEL_VERSION

app = FastAPI()

@app.get("/")
def home():
    return {'message': 'INSURANCE PREMIUM PREDICTOR API'}

@app.get("/health")
def health_check():
    return {'status': 'OK'}

@app.post("/predict",response_model=PredictionResponse)
def predict_premium(data: UserInput):
    # Convert input to dictionary
    user_input = data.model_dump()
    
    # Get prediction
    prediction = predict_output(user_input)
    
    #return {"prediction": str(prediction)}
    return prediction
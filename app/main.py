from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io

from app.validation import validate_and_clean
from app.model import predict
from app.schemas import PredictionInput, PredictionOutput
from app.database import init_db, log_upload

app = FastAPI(title="Healthcare Data Validation & Analytics API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

@app.get("/")
def root():
    return {"status": "ok", "message": "Healthcare Data Validation & Analytics API"}

@app.post("/validate")
async def validate_csv(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(400, "Please upload a CSV file")

    contents = await file.read()
    df = pd.read_csv(io.BytesIO(contents))

    result = validate_and_clean(df)
    log_upload(file.filename, result.row_count, len(result.warnings))

    return result.to_dict()

@app.post("/predict", response_model=PredictionOutput)
def predict_risk(data: PredictionInput):
    features = [
        data.Pregnancies, data.Glucose, data.BloodPressure, data.SkinThickness,
        data.Insulin, data.BMI, data.DiabetesPedigreeFunction, data.Age
    ]
    result = predict(features)
    return result
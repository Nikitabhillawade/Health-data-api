from pydantic import BaseModel

class PredictionInput(BaseModel):
    Pregnancies: int
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int

class PredictionOutput(BaseModel):
    prediction: int
    risk_label: str
    confidence: float
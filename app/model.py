import pickle
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "ml", "diabetes_model.pkl")

# We will load the model once it is trained later
model = None

def load_model_if_exists():
    global model
    if os.path.exists(MODEL_PATH) and model is None:
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)

def predict(features: list) -> dict:
    load_model_if_exists()
    if model is None:
        return {"prediction": 0, "risk_label": "Model not trained yet", "confidence": 0.0}
        
    pred = model.predict([features])[0]
    proba = model.predict_proba([features])[0]
    confidence = float(max(proba))
    label = "High Risk" if pred == 1 else "Low Risk"
    return {"prediction": int(pred), "risk_label": label, "confidence": round(confidence, 3)}
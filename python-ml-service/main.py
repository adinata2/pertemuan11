from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np
from typing import List, Optional

app = FastAPI(
    title="Hipotermia ML Service",
    description="AI/ML Inference Service untuk Prediksi Risiko Hipotermia",
    version="1.0.0"
)

try:
    model = joblib.load("model_hipotermia.pkl")
except Exception as e:
    print(f"Error loading model: {e}")

class PredictRequest(BaseModel):
    features: List[float]
    user_id: Optional[str] = None

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "python-ml-fastapi"}

@app.post("/predict")
async def predict(req: PredictRequest):
    try:
        X = np.array(req.features).reshape(1, -1)
        pred = model.predict(X)
        proba = model.predict_proba(X)
        
        status_risiko = "Risiko Hipotermia" if pred[0] == 1 else "Aman"
        
        return {
            "prediction": int(pred[0]),
            "status": status_risiko,
            "confidence": float(proba.max()),
            "service": "python-ml-fastapi"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
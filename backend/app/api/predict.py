from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import joblib
import os, numpy as np

router = APIRouter()

MODEL_PATH = os.environ.get("MODEL_PATH", "app/model/model.joblib")
try:
    MODEL = joblib.load(MODEL_PATH)
except Exception:
    MODEL = None

class LocationIn(BaseModel):
    lat: float
    lng: float

@router.post("/")
def predict_price(loc: LocationIn):
    # Prototype: mocked data. Replace with DB queries for production.

    # 1) circle rate (mock)
    circle_rate = 50000.0  # per sq yard - replace with DB lookup

    # 2) demand & connectivity (mock normalized 0-1)
    demand = 0.72
    connectivity = 0.85

    if MODEL is None:
        pred = circle_rate * (1 + 0.2 * demand + 0.15 * connectivity)
    else:
        X = np.array([[circle_rate, demand, connectivity]])
        pred = float(MODEL.predict(X)[0])

    # mock market price from scraped listings (replace with DB)
    market_price = 64000.0

    # valuation logic
    if market_price > pred * 1.10:
        status = "Overvalued"
    elif market_price < pred * 0.90:
        status = "Undervalued"
    else:
        status = "Fair"

    return {
        "location": {"lat": loc.lat, "lng": loc.lng},
        "predicted_price": round(pred, 2),
        "circle_rate": circle_rate,
        "demand_score": demand,
        "connectivity_index": connectivity,
        "market_price": market_price,
        "status": status
    }


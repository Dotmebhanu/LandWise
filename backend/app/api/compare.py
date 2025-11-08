from fastapi import APIRouter
from pydantic import BaseModel
import requests
from typing import List

router = APIRouter()

class TwoLocations(BaseModel):
    points: List[dict]  # [{lat:, lng:}, {lat:, lng:}]

@router.post("/")
def compare_points(payload: TwoLocations):
    if len(payload.points) != 2:
        return {"error": "provide exactly 2 points"}
    results = []
    for p in payload.points:
        try:
            resp = requests.post("http://localhost:8000/predict/", json=p, timeout=5)
            results.append(resp.json())
        except Exception as e:
            results.append({"error": str(e), "point": p})
    summary = {
        "locationA": results[0],
        "locationB": results[1]
    }
    return summary

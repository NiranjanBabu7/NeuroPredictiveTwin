from fastapi import APIRouter, Query
from typing import List
from app.models.predictive_maintenance import predict_rul
from app.models.predict_quality import predict_quality
from app.models.anomaly_detection import detect_anomaly

router = APIRouter()

@router.get("/predict_rul")
def get_rul(sensor_data: List[float] = Query(..., description="List of 10 sensor readings")):
    rul = predict_rul(sensor_data)
    return {"predicted_RUL": rul}

@router.get("/predict_quality")
def get_quality(process_params: List[float] = Query(..., description="List of 5 process parameters")):
    quality = predict_quality(process_params)
    return {"predicted_quality": quality}

@router.get("/detect_anomaly")
def get_anomaly(sensor_data: List[float] = Query(..., description="List of 10 sensor readings")):
    anomaly = detect_anomaly(sensor_data)
    return {"anomaly_detected": anomaly}


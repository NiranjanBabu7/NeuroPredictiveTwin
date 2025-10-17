import numpy as np

def detect_anomaly(sensor_data):
    data = np.array(sensor_data, dtype=float)
    threshold = 0.9
    return bool(np.any(data > threshold))


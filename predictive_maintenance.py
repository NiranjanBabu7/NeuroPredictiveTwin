import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

def build_dummy_rul_model(input_len=10):
    model = Sequential([
        LSTM(50, input_shape=(input_len, 1)),
        Dense(1)
    ])
    model.compile(optimizer='adam', loss='mse')
    return model

rul_model = build_dummy_rul_model()

def predict_rul(sensor_data):
    data = np.array(sensor_data, dtype=float).reshape((1, len(sensor_data), 1))
    prediction = rul_model.predict(data, verbose=0)
    return float(prediction[0][0])


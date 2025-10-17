import numpy as np
from sklearn.ensemble import RandomForestClassifier

def build_dummy_quality_model(input_len=5):
    model = RandomForestClassifier()
    X_train = np.random.rand(100, input_len)
    y_train = np.random.randint(0, 2, 100)
    model.fit(X_train, y_train)
    return model

quality_model = build_dummy_quality_model()

def predict_quality(process_params):
    data = np.array(process_params, dtype=float).reshape(1, -1)
    prediction = quality_model.predict(data)
    return int(prediction[0])


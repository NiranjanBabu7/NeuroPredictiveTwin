import numpy as np

def normalize(data):
    data = np.array(data)
    return (data - np.min(data)) / (np.max(data) - np.min(data))

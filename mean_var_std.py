import numpy as np


def calculate(lst):
    if len(lst) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(lst).reshape(3, 3)

    operations = {
        "mean": np.mean,
        "variance": np.var,
        "standard deviation": np.std,
        "max": np.max,
        "min": np.min,
        "sum": np.sum,
    }

    result = {}
    for key, func in operations.items():
        axis0 = func(matrix, axis=0).tolist()
        axis1 = func(matrix, axis=1).tolist()
        flat = func(matrix).item()
        result[key] = [axis0, axis1, flat]

    return result
import numpy as np

def sigmoid(x):
    x = np.asarray(x, dtype=float)

    result = np.empty_like(x)

    positive = x >= 0

    result[positive] = 1 / (1 + np.exp(-x[positive]))

    exp_x = np.exp(x[~positive])
    result[~positive] = exp_x / (1 + exp_x)

    return result
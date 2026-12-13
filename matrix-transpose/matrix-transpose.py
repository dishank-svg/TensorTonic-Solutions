
import numpy as np

def matrix_transpose(A):
    A = np.array(A)

    rows, cols = A.shape

    # Create an empty matrix of shape (cols, rows)
    result = np.zeros((cols, rows), dtype=A.dtype)

    # Manually copy elements to transposed positions
    for i in range(rows):
        for j in range(cols):
            result[j, i] = A[i, j]

    return result
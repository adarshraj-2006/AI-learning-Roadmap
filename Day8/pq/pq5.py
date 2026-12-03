# Matrices, multiplication, transpose; implement and verify matrix products. 
import numpy as np

def transpose(A):
    return [[A[i][j] for i in range(len(A))]
            for j in range(len(A[0]))]


def multiply(A, B):
    if len(A[0]) != len(B):
        raise ValueError("Dimension mismatch")

    result = []

    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            total = 0
            for k in range(len(B)):
                total += A[i][k] * B[k][j]
            row.append(total)
        result.append(row)

    return result


A = [[1, 2, 3], [4, 5, 6]]
B = [[7, 8], [9, 10], [11, 12]]

print("Transpose:", transpose(A))
print("Product:", multiply(A, B))

# Verify with NumPy
assert np.array_equal(transpose(A), np.array(A).T)
assert np.array_equal(multiply(A, B), np.array(A) @ np.array(B))

print("Verified!")
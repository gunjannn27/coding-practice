import numpy as np
from scipy.linalg import solve

A = np.array([
    [2, 3],
    [3, 2]
])

B = np.array([8, 7])
solution = solve(A, B)

print("Value of x:", solution[0])
print("Value of y:", solution[1])

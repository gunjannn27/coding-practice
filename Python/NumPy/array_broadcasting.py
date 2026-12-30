import numpy as np
matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
numbers = np.array([1, 2, 3])
print("Original Matrix:")
print(matrix)
print("\nNumbers:")
print(numbers)
result = matrix + numbers
print("\nAfter Broadcasting:")
print(result)
scaled = matrix * 2
print("\nAfter Scalar Multiplication:")
print(scaled)

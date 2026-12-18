import numpy as np
from scipy import linalg

# Create a matrix
matrix = np.array([[1, 2], [3, 4]])

print("Original Matrix:")
print(matrix)

# Calculate determinant
print("\nDeterminant:")
print(linalg.det(matrix))

# Calculate inverse
print("\nInverse Matrix:")
print(linalg.inv(matrix))

# Calculate eigenvalues
print("\nEigenvalues:")
print(linalg.eigvals(matrix))

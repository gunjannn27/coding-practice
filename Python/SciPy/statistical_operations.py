import numpy as np
from scipy import stats
numbers = [10, 20, 20, 30, 40, 20, 50]

# Calculate mean
mean = np.mean(numbers)

# Calculate median
median = np.median(numbers)

# Calculate mode
mode = stats.mode(numbers, keepdims=False)
print("Numbers:", numbers)
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode.mode)

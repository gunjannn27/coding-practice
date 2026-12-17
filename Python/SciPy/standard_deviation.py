import numpy as np
from scipy import stats

numbers = [10, 20, 30, 40, 50]
print("Numbers:", numbers)

print("Mean:", np.mean(numbers))
print("Standard Deviation:", np.std(numbers))
print("Variance:", np.var(numbers))
print("Z-Scores:", stats.zscore(numbers))

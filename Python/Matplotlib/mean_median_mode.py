import numpy as np
from scipy import stats
data = [10, 20, 20, 30, 40, 50]
mean = np.mean(data)
median = np.median(data)
mode = stats.mode(data, keepdims=False)
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode.mode)

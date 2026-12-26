import numpy as np
from scipy.optimize import curve_fit
x = np.array([1, 2, 3, 4, 5])
y = np.array([3, 5, 7, 9, 11])
def linear_function(x, a, b):
    return a * x + b
parameters, covariance = curve_fit(linear_function, x, y)
a, b = parameters
print("Slope:", round(a, 2))
print("Intercept:", round(b, 2))
prediction = linear_function(6, a, b)
print("Predicted value at x=6:", round(prediction, 2))

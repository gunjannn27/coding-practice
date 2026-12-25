from scipy.integrate import quad
def function(x):
    return x ** 2
result, error = quad(function, 0, 3)
print("Integration Result:", result)
print("Estimated Error:", error)

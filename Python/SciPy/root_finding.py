from scipy.optimize import bisect
def equation(x):
    return x**2 - 4
root = bisect(equation, 0, 5)
print("Root of the equation:", root)
print("Equation result:", equation(root))

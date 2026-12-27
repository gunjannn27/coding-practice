from scipy.optimize import minimize
def objective(x):
    return (x[0] - 5) ** 2 + (x[1] - 3) ** 2
initial_guess = [0, 0]
result = minimize(objective, initial_guess)
print("Optimization Successful:", result.success)
print("Optimal Values:", result.x)
print("Minimum Function Value:", result.fun)

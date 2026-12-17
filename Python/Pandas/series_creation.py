import pandas as pd

numbers = [10, 20, 30, 40, 50]
series = pd.Series(numbers)

print("Pandas Series:")
print(series)

print("\nFirst Element:", series[0])
print("Second Element:", series[1])
print("Maximum:", series.max())
print("Minimum:", series.min())

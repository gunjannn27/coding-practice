import pandas as pd
data = {
    "Name": ["Riya", "Amit", "Neha", "John"],
    "Marks": [85, 92, 78, 95]
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
sorted_df = df.sort_values(by="Marks", ascending=False)
print("\nDataFrame Sorted by Marks:")
print(sorted_df)

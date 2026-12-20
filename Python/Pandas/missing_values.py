import pandas as pd

data = {
    "Name": ["Amit", "Riya", "John", "Neha"],
    "Marks": [85, None, 90, None]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

df["Marks"] = df["Marks"].fillna(0)

print("\nAfter Replacing Missing Values:")
print(df)

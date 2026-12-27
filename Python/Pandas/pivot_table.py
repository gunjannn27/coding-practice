import pandas as pd
data = {
    "Name": ["Amit", "Riya", "Amit", "Riya", "Amit", "Riya"],
    "Subject": ["Math", "Math", "Science", "Science", "English", "English"],
    "Marks": [85, 90, 78, 88, 92, 95]
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)
pivot = pd.pivot_table(
    df,
    values="Marks",
    index="Name",
    columns="Subject",
    aggfunc="mean"
)

print("\nPivot Table:")
print(pivot)

import pandas as pd

data = {
    "Name": ["Amit", "Riya", "Rahul", "Priya"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 92, 65, 88]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nStudents scoring more than 80:")
result = df[df["Marks"] > 80]
print(result)

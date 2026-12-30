import pandas as pd
data = {
    "Name": ["Amit", "Riya", "Rahul", "Priya"],
    "Marks": [85, 42, 76, 91]
}
df = pd.DataFrame(data)
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail
df["Grade"] = df["Marks"].apply(calculate_grade)
print("Student Results:")
print(df)

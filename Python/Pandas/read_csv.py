import pandas as pd

data = {
    "Name": ["Amit", "Riya", "Rahul"],
    "Age": [20, 21, 22],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

df.to_csv("students.csv", index=False)

students = pd.read_csv("students.csv")

print("Student Data:")
print(students)

print("\nStudent Names:")
print(students["Name"])

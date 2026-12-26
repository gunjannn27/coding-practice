import pandas as pd
students = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Amit", "Riya", "Neha"]
})

marks = pd.DataFrame({
    "ID": [1, 2, 3],
    "Marks": [85, 90, 95]
})
merged = pd.merge(students, marks, on="ID")
print("Students DataFrame:")
print(students)
print("\nMarks DataFrame:")
print(marks)
print("\nMerged DataFrame:")
print(merged)

student = {
    "name": "Gunjan",
    "age": 21,
    "course": "B.Tech CSE"
}

print("Original Dictionary:", student)

student["marks"] = 90
print("After Adding:", student)

student["age"] = 22
print("After Updating:", student)

student.pop("course")
print("After Removing:", student)

print("Student Name:", student["name"])

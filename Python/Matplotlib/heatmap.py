import matplotlib.pyplot as plt
import numpy as np
data = np.array([
    [85, 90, 78],
    [70, 88, 92],
    [95, 76, 84]
])

subjects = ["Math", "Science", "English"]
students = ["Amit", "Riya", "Rahul"]

plt.imshow(data, cmap="YlOrRd")

plt.colorbar(label="Marks")

plt.xticks(range(len(subjects)), subjects)
plt.yticks(range(len(students)), students)

for i in range(len(students)):
    for j in range(len(subjects)):
        plt.text(j, i, data[i, j], ha="center", va="center")

plt.title("Student Marks Heatmap")
plt.xlabel("Subjects")
plt.ylabel("Students")

plt.tight_layout()
plt.show()

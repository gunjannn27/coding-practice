import matplotlib.pyplot as plt

subjects = ["Python", "Java", "DBMS", "DSA"]
study_hours = [5, 3, 4, 2]

plt.pie(
    study_hours,
    labels=subjects,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Study Time Distribution")
plt.show()

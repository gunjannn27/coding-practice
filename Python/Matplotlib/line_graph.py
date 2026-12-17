import matplotlib.pyplot as plt
days = [1, 2, 3, 4, 5]
study_hours = [2, 3, 4, 3, 5]

# Create a line graph
plt.plot(days, study_hours, marker='o')
plt.title("Daily Study Hours")
plt.xlabel("Days")
plt.ylabel("Study Hours")
plt.show()

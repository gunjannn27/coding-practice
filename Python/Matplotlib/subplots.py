import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y1 = [10, 20, 30, 40, 50]
y2 = [5, 15, 25, 35, 45]

plt.subplot(1, 2, 1)
plt.plot(x, y1, marker="o")
plt.title("Line Graph")
plt.xlabel("X")
plt.ylabel("Y1")

plt.subplot(1, 2, 2)
plt.bar(x, y2)
plt.title("Bar Graph")
plt.xlabel("X")
plt.ylabel("Y2")

plt.tight_layout()
plt.show()

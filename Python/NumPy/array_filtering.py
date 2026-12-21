import numpy as np

arr = np.array([10, 25, 30, 45, 50, 65, 70])

even_numbers = arr[arr % 2 == 0]

greater_than_40 = arr[arr > 40]

print("Original Array:", arr)
print("Even Numbers:", even_numbers)
print("Numbers Greater Than 40:", greater_than_40)

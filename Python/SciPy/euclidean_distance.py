from scipy.spatial.distance import euclidean

point1 = (2, 3)
point2 = (5, 7)

distance = euclidean(point1, point2)

print("First Point:", point1)
print("Second Point:", point2)
print("Euclidean Distance:", distance)

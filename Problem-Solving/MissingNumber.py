numbers = [1, 2, 3, 5, 6]
n = 6
expected_sum = n * (n + 1) // 2
actual_sum = sum(numbers)
missing = expected_sum - actual_sum
print("Given Numbers:", numbers)
print("Missing Number:", missing)

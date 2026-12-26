
with open("sample.txt", "w") as file:
    file.write("Welcome to Python File Handling!\n")
    file.write("Learning Python step by step.")


with open("sample.txt", "r") as file:
    content = file.read()

print("File Content:")
print(content)

with open("sample.txt", "a") as file:
    file.write("\nThis is a new line.")

print("\nUpdated File Content:")

with open("sample.txt", "r") as file:
    print(file.read())

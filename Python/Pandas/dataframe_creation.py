import pandas as pd

# Creating a dictionary
data = {
    "Name": ["Gunjan", "Rahul", "Priya", "Aman"],
    "Age": [21, 22, 20, 21],
    "Marks": [85, 90, 88, 78]
}

# Creating a DataFrame
df = pd.DataFrame(data)

# Displaying the DataFrame
print("Student Data:")
print(df)

# Displaying column names
print("\nColumn Names:")
print(df.columns)

# Displaying first two rows
print("\nFirst Two Rows:")
print(df.head(2))

import pandas as pd
data = {
    "Day": [1, 2, 3, 4, 5, 6, 7],
    "Sales": [100, 150, 120, 180, 200, 170, 220]
}
df = pd.DataFrame(data)
df["Rolling Average"] = (
    df["Sales"].rolling(window=3).mean()
)
print("Sales Data with Rolling Average:")
print(df.round(2))

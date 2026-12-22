import pandas as pd

data = {
    "Name": ["Alex", "Bob", "Charlie", "David", "Emma"],
    "Age": [12, 13, 12, 14, 13],
    "Maths": [85, 90, None, 78, 95],
    "Science": [88, None, 92, 80, 98]
}

df = pd.DataFrame(data)

# print(df)

# print(df.loc[2])

# print(df.loc[0, "Maths"])

# print(df.loc[1:3])

# print(df.loc[0:2, ["Name", "Maths"]])
print(df.iloc[0])

print(df.iloc[0, 2])

print(df.iloc[0:3])

print(df.iloc[0:3, 0:2])

print(df.iloc[-1])
import pandas as pd

df = pd.read_csv("/Users/anurag/Downloads/Python-Learning/datasets/Pokemon.csv")

# Clean and organize
df.columns = df.columns.str.upper()
df.set_index("NAME", inplace=True)
df.drop(columns=["#"], inplace=True)

# Check missing values
print(df.isnull().sum())

# Handle missing values
df["TYPE 2"] = df["TYPE 2"].fillna(df["TYPE 1"])

# Check remaining missing values
print(df.isnull().sum())

# Generate statistics
df.describe()
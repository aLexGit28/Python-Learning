import pandas as pd

df = pd.read_csv("/Users/anurag/Downloads/Python-Learning/datasets/Pokemon.csv")
# print(df.head())

#Clean and Organize
df.columns = df.columns.str.upper()
df.set_index("NAME", inplace=True)
df.drop(columns=['#'], inplace=True)

print('Check Dataset Again!!!')
print(df.head())

#Check for Missing values
print(df.isnull().sum())

#Handle the missing values
df['TYPE 2'] = df['TYPE 2'].fillna(df["TYPE 1"])
#Check again for the missing data
print(df.isnull().sum())

#generate Statistics
print(df.describe())

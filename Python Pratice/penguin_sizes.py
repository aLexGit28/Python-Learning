import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'datasets/Screenshot 2026-12-08 at 5.02.56 AM.csv')

# Display the dataset
print(df)

# Statistical summary
print(df.describe())

# Display the first 5 rows
print(df.head())

# Check missing values
print(df.isnull().sum())

# Distribution of penguin species
print(df["species"].value_counts())

sns.barplot(data=df, x="species", y="body_mass_g")

plt.title("Body Mass of Penguin Species")
plt.xlabel("Species")
plt.ylabel("Body Mass (g)")
plt.show()

sns.boxplot(data=df[["culmen_length_mm",
                     "culmen_depth_mm",
                     "flipper_length_mm"]])

plt.title("Penguin Measurements")
plt.ylabel("Measurements (mm)")
plt.xticks(rotation=15)
plt.show()


sns.scatterplot(data=df,
                x="culmen_length_mm",
                y="culmen_depth_mm",
                hue="species")

plt.title("Culmen Length vs Culmen Depth")
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Culmen Depth (mm)")
plt.show()
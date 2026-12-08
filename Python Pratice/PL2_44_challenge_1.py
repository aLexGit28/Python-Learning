import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Create the DataFrame
data = {
    "Student": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Math": [90, 85, 78, 88, 92],
    "Science": [85, 87, 90, 80, 88],
    "English": [88, 91, 82, 79, 85]
}

df = pd.DataFrame(data)

print("Original Dataframe:")
print(df)

# 2. Calculate average scores
print("\nAverage Scores:")
print(df[["Math", "Science", "English"]].mean())

# 3. Convert wide format into long format
df_melted = pd.melt(
    df,
    id_vars=["Student"],
    var_name="Subject",
    value_name="Score"
)

# 4. Create a grouped bar plot
sns.barplot(
    data=df_melted,
    x="Student",
    y="Score",
    hue="Subject"
)

plt.title("Student Scores by Subject")
plt.show()
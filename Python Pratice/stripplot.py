import seaborn as sns
import matplotlib.pyplot as plt

user_type = ["Free", "Free", "Free",
             "Premium", "Premium", "Premium"]

listening_hours = [2, 3, 4, 6, 7, 8]

sns.stripplot(
    x=user_type,
    y=listening_hours,
    jitter=True,
    size=10,
    hue=user_type,
    palette="Set2",
    legend=False
)

plt.title("Music App Usage by Subscription Type")
plt.xlabel("User Type")
plt.ylabel("Daily Listening Hours")

plt.show()
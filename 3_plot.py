# Import pandas to read the CSV file
import pandas as pd

# Import seaborn and matplotlib to create and save the bar chart
import matplotlib.pyplot as plt
import seaborn as sns

# Read the survival rates from the CSV file
survival = pd.read_csv("survival.csv")

# Draw a bar for each sex using its survival rate
sns.barplot(data=survival, x="Sex", y="Survived")

# Add labels and a title to the chart
plt.xlabel("Sex")
plt.ylabel("Survival rate")
plt.title("Survival rate by sex")

# Save the chart as a PNG file
plt.savefig("survival.png")

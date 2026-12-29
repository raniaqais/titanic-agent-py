# Import pandas for working with CSV files
import pandas as pd

# Read the third-class passengers from the CSV file
third_class = pd.read_csv("third_class.csv")

# Calculate the average survival rate for each sex
survival = third_class.groupby("Sex").agg({"Survived": "mean"})

# Save the survival rates to a new CSV file
survival.to_csv("survival.csv")

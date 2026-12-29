# Load the original Titanic data
import pandas as pd

# Read the Titanic data from the CSV file
titanic = pd.read_csv("titanic.csv")

# Keep only passengers in third class
third_class = titanic.loc[titanic["Pclass"] == 3]

# Save the third-class passengers to a new CSV file
third_class.to_csv("third_class.csv", index=False)

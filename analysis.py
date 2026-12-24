import pandas as pd

# reading  electricity dataset using pandas
df = pd.read_csv("household_power_consumption.txt", sep=";")

# checking data is loaded or no
print(df.head())
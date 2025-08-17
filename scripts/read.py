import pandas as pd

df1 = pd.read_csv("./archive/mturkfitbit_export_3.12.16-4.11.16/Fitabase Data 3.12.16-4.11.16/dailyActivity_merged.csv")
df2 = pd.read_csv("./archive/mturkfitbit_export_4.12.16-5.12.16/Fitabase Data 4.12.16-5.12.16/dailyActivity_merged.csv")

daily_activity = pd.concat([df1, df2], ignore_index=True)
print(daily_activity.head())

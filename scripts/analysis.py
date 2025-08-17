import pandas as pd
import os
import matplotlib.pyplot as plt

# Folder path (CSV files)
folder = r"C:\Users\pagid\Desktop\fitbit\archive\mturkfitbit_export_3.12.16-4.11.16\Fitabase Data 3.12.16-4.11.16"

# Folder path to save graphs
save_path = r"C:\Users\pagid\Pictures\FITBIT"

# Dictionary to store datasets
datasets = {}

# Loop through all CSVs in the folder
for file in os.listdir(folder):
    if file.endswith(".csv"):
        path = os.path.join(folder, file)
        datasets[file] = pd.read_csv(path)

# Select one dataset (daily activity as example)
df = datasets["dailyActivity_merged.csv"]

# Show first 5 rows
print(df.head())

# Step 2: Basic Data Exploration
print("Shape:", df.shape)
print("\nColumns:\n", df.columns)
print("\nMissing values:\n", df.isnull().sum())
print("\nSummary statistics:\n", df.describe())

# Step 3: Data Cleaning

# 1. Check for duplicates
duplicates = df.duplicated().sum()
print("\nDuplicate rows:", duplicates)

# Drop duplicates if any
df = df.drop_duplicates()

# 2. Convert ActivityDate to datetime
df['ActivityDate'] = pd.to_datetime(df['ActivityDate'], format='%m/%d/%Y')

# 3. Sort by date for better readability
df = df.sort_values(by=['Id', 'ActivityDate'])

# 4. Quick check for zero values in important columns
print("\nZero values in key columns:")
print((df[['TotalSteps','Calories']] == 0).sum())

# Step 4: Data Visualization

# 1. Average Daily Steps over time (all users combined)
daily_steps = df.groupby('ActivityDate')['TotalSteps'].mean()

plt.figure(figsize=(10,5))
plt.plot(daily_steps.index, daily_steps.values, marker='o', color='blue')
plt.title("Average Daily Steps (All Users)")
plt.xlabel("Date")
plt.ylabel("Steps")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(save_path, "avg_daily_steps.png"))
plt.close()

# 2. Calories vs Steps (correlation)
plt.figure(figsize=(6,6))
plt.scatter(df['TotalSteps'], df['Calories'], alpha=0.5, color='green')
plt.title("Calories vs Steps")
plt.xlabel("Total Steps")
plt.ylabel("Calories")
plt.tight_layout()
plt.savefig(os.path.join(save_path, "calories_vs_steps.png"))
plt.close()

# 3. Distribution of activity minutes
activity_minutes = df[['VeryActiveMinutes','FairlyActiveMinutes','LightlyActiveMinutes','SedentaryMinutes']].sum()

plt.figure(figsize=(8,5))
activity_minutes.plot(kind='bar', color=['red','orange','green','blue'])
plt.title("Total Activity Minutes Distribution")
plt.ylabel("Minutes")
plt.tight_layout()
plt.savefig(os.path.join(save_path, "activity_minutes.png"))
plt.close()

# Step 5: Per-user Insights

# 1. Average steps per user
avg_steps_per_user = df.groupby('Id')['TotalSteps'].mean().sort_values(ascending=False)
print("\nTop 5 most active users (by avg steps):\n", avg_steps_per_user.head())
print("\nTop 5 least active users (by avg steps):\n", avg_steps_per_user.tail())

# 2. Average calories burned per user
avg_calories_per_user = df.groupby('Id')['Calories'].mean().sort_values(ascending=False)
print("\nTop 5 users with highest avg calories burned:\n", avg_calories_per_user.head())

# 3. Correlation check
corr = df[['TotalSteps','TotalDistance','Calories']].corr()
print("\nCorrelation Matrix:\n", corr)

# 4. Plot avg steps per user (bar chart)
plt.figure(figsize=(12,5))
avg_steps_per_user.plot(kind='bar', color='skyblue')
plt.title("Average Steps Per User")
plt.ylabel("Steps")
plt.xlabel("User ID")
plt.tight_layout()
plt.savefig(os.path.join(save_path, "avg_steps_per_user.png"))
plt.close()

# Step 6: Final Insights Summary

print("\n--- FINAL INSIGHTS ---")

# General daily activity level
print(f"Average daily steps (all users): {df['TotalSteps'].mean():.0f}")

# Active vs inactive users
print("Most active user avg steps:", avg_steps_per_user.head(1).values[0])
print("Least active user avg steps:", avg_steps_per_user.tail(1).values[0])

# Calories insights
print("Highest avg calories burned:", avg_calories_per_user.head(1).values[0])

# Correlation takeaway
print("\nCorrelation Insights:\n", corr)

# Pie chart for total activity minutes
plt.figure(figsize=(6,6))
activity_minutes.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['red','orange','green','blue'])
plt.title("Overall Activity Breakdown")
plt.ylabel("")
plt.tight_layout()
plt.savefig(os.path.join(save_path, "activity_pie.png"))
plt.close()

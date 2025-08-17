import pandas as pd
import os
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# ==============================
# Step 1: Load Data
# ==============================
folder = r"C:\Users\pagid\Desktop\fitbit\archive\mturkfitbit_export_3.12.16-4.11.16\Fitabase Data 3.12.16-4.11.16"

datasets = {}
for file in os.listdir(folder):
    if file.endswith(".csv"):
        path = os.path.join(folder, file)
        datasets[file] = pd.read_csv(path)

# Daily activity dataset
df = datasets["dailyActivity_merged.csv"]

# ==============================
# Step 2: Basic Data Exploration
# ==============================
print(df.head())
print("Shape:", df.shape)
print("\nColumns:\n", df.columns)
print("\nMissing values:\n", df.isnull().sum())
print("\nSummary statistics:\n", df.describe())

# ==============================
# Step 3: Data Cleaning
# ==============================
print("\nDuplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
df['ActivityDate'] = pd.to_datetime(df['ActivityDate'], format='%m/%d/%Y')
df = df.sort_values(by=['Id', 'ActivityDate'])
print("\nZero values in key columns:")
print((df[['TotalSteps', 'Calories']] == 0).sum())

# ==============================
# Step 4: Data Visualization
# ==============================
# 1. Average Daily Steps
daily_steps = df.groupby('ActivityDate')['TotalSteps'].mean()
plt.figure(figsize=(10, 5))
plt.plot(daily_steps.index, daily_steps.values, marker='o', color='blue')
plt.title("Average Daily Steps (All Users)")
plt.xlabel("Date")
plt.ylabel("Steps")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("avg_daily_steps.png")  # save graph
plt.close()

# 2. Calories vs Steps
plt.figure(figsize=(6, 6))
plt.scatter(df['TotalSteps'], df['Calories'], alpha=0.5, color='green')
plt.title("Calories vs Steps")
plt.xlabel("Total Steps")
plt.ylabel("Calories")
plt.tight_layout()
plt.savefig("calories_vs_steps.png")
plt.close()

# 3. Activity Minutes Distribution
activity_minutes = df[['VeryActiveMinutes', 'FairlyActiveMinutes',
                       'LightlyActiveMinutes', 'SedentaryMinutes']].sum()
plt.figure(figsize=(8, 5))
activity_minutes.plot(kind='bar', color=['red', 'orange', 'green', 'blue'])
plt.title("Total Activity Minutes Distribution")
plt.ylabel("Minutes")
plt.tight_layout()
plt.savefig("activity_minutes.png")
plt.close()

# ==============================
# Step 5: Per-user Insights
# ==============================
avg_steps_per_user = df.groupby('Id')['TotalSteps'].mean().sort_values(ascending=False)
avg_calories_per_user = df.groupby('Id')['Calories'].mean().sort_values(ascending=False)
corr = df[['TotalSteps', 'TotalDistance', 'Calories']].corr()

plt.figure(figsize=(12, 5))
avg_steps_per_user.plot(kind='bar', color='skyblue')
plt.title("Average Steps Per User")
plt.ylabel("Steps")
plt.xlabel("User ID")
plt.tight_layout()
plt.savefig("avg_steps_per_user.png")
plt.close()

# ==============================
# Step 6: Final Insights
# ==============================
final_summary = f"""
--- FINAL INSIGHTS ---
Average daily steps (all users): {df['TotalSteps'].mean():.0f}
Most active user avg steps: {avg_steps_per_user.head(1).values[0]}
Least active user avg steps: {avg_steps_per_user.tail(1).values[0]}
Highest avg calories burned: {avg_calories_per_user.head(1).values[0]}

Correlation Matrix:
{corr}
"""

print(final_summary)

# Pie chart for total activity minutes
plt.figure(figsize=(6, 6))
activity_minutes.plot(kind='pie', autopct='%1.1f%%', startangle=90,
                      colors=['red', 'orange', 'green', 'blue'])
plt.title("Overall Activity Breakdown")
plt.ylabel("")
plt.tight_layout()
plt.savefig("activity_pie.png")
plt.close()

# ==============================
# Step 7A: PDF Report Generation
# ==============================
pdf_file = "Fitbit_Report.pdf"
c = canvas.Canvas(pdf_file, pagesize=letter)
width, height = letter

# Title
c.setFont("Helvetica-Bold", 18)
c.drawCentredString(width/2, height-50, "Fitbit Data Analysis Report")

# Summary text
c.setFont("Helvetica", 12)
text_obj = c.beginText(40, height-100)
for line in final_summary.split("\n"):
    text_obj.textLine(line)
c.drawText(text_obj)

# Add images
y_pos = 300
for img in ["avg_daily_steps.png", "calories_vs_steps.png",
            "activity_minutes.png", "avg_steps_per_user.png", "activity_pie.png"]:
    if os.path.exists(img):
        c.drawImage(img, 50, y_pos, width=500, preserveAspectRatio=True, mask='auto')
        y_pos -= 220
        if y_pos < 100:  # new page if not enough space
            c.showPage()
            y_pos = height - 200

c.save()
print(f"\nPDF Report generated: {pdf_file}")

# Fix for Windows font issues
import matplotlib
matplotlib.use('Agg')  # Non-GUI backend (avoids hanging)
import matplotlib.pyplot as plt
import pandas as pd

# Load dataset
df = pd.read_csv("data.csv")
print("📊 Student Data:\n", df)

# Calculate average marks for each student
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)
print("\n📈 Student Averages:\n", df[["Name", "Average"]])

# Find the topper
topper = df.loc[df["Average"].idxmax()]
print(f"\n🏆 Topper: {topper['Name']} with {topper['Average']} marks")

# Subject-wise average
subject_avg = df[["Math", "Science", "English"]].mean()
print("\n📊 Subject-wise Averages:\n", subject_avg)

# Visualization - Subject Average
plt.figure(figsize=(6,4))
subject_avg.plot(kind="bar", color=["#4CAF50", "#2196F3", "#FF5722"])
plt.title("Average Marks per Subject")
plt.ylabel("Marks")
plt.xlabel("Subjects")
plt.tight_layout()
plt.savefig("charts.png")  # Saves chart as PNG
plt.close()  # Close the figure

# Visualization - Student Performance
plt.figure(figsize=(6,4))
df.plot(x="Name", y=["Math", "Science", "English"], kind="bar")
plt.title("Student Performance in Each Subject")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("student_performance.png")  # Saves chart as PNG
plt.close()

import requests
import pandas as pd
import matplotlib.pyplot as plt

url = "http://127.0.0.1:5000/students"

print("Fetching data from API...")
response = requests.get(url, timeout=5)
data = response.json()

df = pd.DataFrame(data)

subjects = ["Hindi", "English", "Science", "Maths", "History", "Geograpgy"]
df["Average"] = df[subjects].mean(axis=1)

print("Overall Class Average:", df["Average"].mean())

# Top 10 students
top_students = df.sort_values("Average", ascending=False).head(10)

# Overall visualization
plt.figure(figsize=(10,6))
plt.bar(top_students["Student_Name"], top_students["Average"], color="teal")
plt.xticks(rotation=45, ha="right")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.title("Top 10 Students by Average Score")
plt.tight_layout()
plt.show()

# Subject-wise visualization
subject_avg = df[subjects].mean()

plt.figure(figsize=(8,5))
plt.bar(subjects, subject_avg, color=["red","orange","green","blue","purple","brown"])
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.title("Subject-wise Average Scores")
plt.tight_layout()
plt.show()

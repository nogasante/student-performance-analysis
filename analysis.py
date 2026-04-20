import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("student_scores.csv")

# Show data
print(df)

# Averages
print("\nAverage Score:", df["Score"].mean())
print("Average Study Hours:", df["StudyHours"].mean())

# Plot graph
plt.scatter(df["StudyHours"], df["Score"])
plt.xlabel("Study Hours")
plt.ylabel("Score")
plt.title("Study Hours vs Score")
plt.show()
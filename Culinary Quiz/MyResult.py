# MyResult.py
# Quiz Results

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ANSWER_FILE = "Answers.txt"

try:
    data = pd.read_csv(
        ANSWER_FILE,
        header=None,
        names=["Name", "Q1", "Q2", "Q3", "Q4", "Score"]
    )
except:
    print("No quiz results found yet.")
    exit()

print("\nParticipants Data")
print(data)

# Statistical Analysis
average_score = data["Score"].mean()
median_score = data["Score"].median()
mean_score = np.mean(data["Score"])

print("\nStatistical Analysis Results")
print("Average Score:", average_score)
print("Median Score:", median_score)
print("Mean Score:", mean_score)

# Total participants
participants = len(data)

print("\nTotal Participants:", participants)

# Participants per question
print("\nTotal Responses per Question")
print("Q1:", data["Q1"].count())
print("Q2:", data["Q2"].count())
print("Q3:", data["Q3"].count())
print("Q4:", data["Q4"].count())

# Plot score distribution
plt.figure(figsize=(6,4))
plt.bar(data["Name"], data["Score"])
plt.title("Quiz Score by Participant")
plt.xlabel("Participants")
plt.ylabel("Score")
plt.show()
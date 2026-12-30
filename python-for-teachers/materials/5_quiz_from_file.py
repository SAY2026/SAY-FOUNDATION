# © 2026 Li Xianyi & SAY Foundation · Haki zote zimehifadhiwa · All rights reserved
# Lesson 5: files - the same quiz, but the teacher changes only the word list
# Keep words.csv in the same folder as this program.
import csv
import random

with open("words.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

random.shuffle(rows)
score = 0
for row in rows:
    answer = input(row["question"] + " = ? ").strip().lower()
    if answer == row["answer"].strip().lower():
        print("Sahihi! (Correct!)")
        score = score + 1
    else:
        print("The answer is:", row["answer"])
print("Score:", score, "out of", len(rows))

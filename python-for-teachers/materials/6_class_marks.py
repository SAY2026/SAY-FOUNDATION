# © 2026 Li Xianyi & SAY Foundation · Haki zote zimehifadhiwa · All rights reserved
# Lesson 6: use real class data - who needs help with which topic?
# Use numbers or codes, never pupils' names.
import csv

with open("marks.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

topics = [column for column in rows[0] if column != "pupil"]
for topic in topics:
    marks = [float(row[topic]) for row in rows]
    average = sum(marks) / len(marks)
    need_help = [row["pupil"] for row in rows if float(row[topic]) < 50]
    print(topic, "- average:", round(average, 1), "- need help:", ", ".join(need_help) or "nobody")

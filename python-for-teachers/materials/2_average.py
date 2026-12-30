# © 2026 Li Xianyi & SAY Foundation · Haki zote zimehifadhiwa · All rights reserved
# Lesson 2: numbers, lists and loops
marks = []
for i in range(5):
    mark = float(input("Mark " + str(i + 1) + ": "))
    marks.append(mark)

average = sum(marks) / len(marks)
print("Average:", round(average, 1))
print("Highest:", max(marks))
print("Lowest:", min(marks))

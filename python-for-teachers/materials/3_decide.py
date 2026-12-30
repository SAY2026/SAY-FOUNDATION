# © 2026 Li Xianyi & SAY Foundation · Haki zote zimehifadhiwa · All rights reserved
# Lesson 3: if, elif and else
mark = float(input("Pupil's mark (0-100): "))

if mark < 0 or mark > 100:
    print("Please type a number from 0 to 100.")
elif mark >= 50:
    print("Vizuri! (Good!) Go to the next lesson.")
else:
    print("Jaribu tena. (Try again.) Do the revision exercise.")

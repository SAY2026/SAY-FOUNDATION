# © 2026 Li Xianyi & SAY Foundation · Haki zote zimehifadhiwa · All rights reserved
# Lesson 4: dictionaries and functions - a small vocabulary quiz
words = {"water": "maji", "tree": "mti", "sun": "jua", "fish": "samaki", "book": "kitabu"}


def ask(english, kiswahili):
    answer = input(english + " = ? ").strip().lower()
    if answer == kiswahili:
        print("Sahihi! (Correct!)")
        return 1
    print("The answer is:", kiswahili)
    return 0


score = 0
for english, kiswahili in words.items():
    score = score + ask(english, kiswahili)
print("Score:", score, "out of", len(words))

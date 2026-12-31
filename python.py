print("Welcome to the Python Quiz Game!")

name = input("Enter your name: ")
score = 0

print(f"\nHello {name}, let's start!\n")

answer1 = input("1. What is the capital of Sri Lanka? ")
if answer1.strip().lower() in ["sri jayawardenepura kotte", "kotte"]:
    print("Correct!")
    score += 1
else:
    print("Wrong! Correct answer is Sri Jayawardenepura Kotte")

answer2 = input("\n2. Which keyword is used to define a function in Python? ")
if answer2.strip().lower() == "def":
    print("Correct!")
    score += 1
else:
    print("Wrong! Correct answer is def")

answer3 = input("\n3. What is 5 + 3? ")
if answer3.strip() == "8":
    print("Correct!")
    score += 1
else:
    print("Wrong! Correct answer is 8")

print(f"\n{name}, your final score is {score}/3")

if score == 3:
    print("Excellent! You got all correct!")
elif score == 2:
    print("Good job!")
elif score == 1:
    print("Not bad, keep practicing!")
else:
    print("Better luck next time!")

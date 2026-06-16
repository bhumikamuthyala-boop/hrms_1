# Ask the user for their score
score_input = input("Enter your exam score (0-100): ")
score = int(score_input)

# Decision making using if, elif, and else
if score >= 90:
    print("Grade: A 🌟")
elif score >= 80:
    print("Grade: B 😎")
elif score >= 70:
    print("Grade: C 👍")
elif score >= 60:
    print("Grade: D 😐")
else:
    print("Grade: F 😢 Better luck next time!")
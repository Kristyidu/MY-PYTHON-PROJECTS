# Dictionary of students and their scores
students_scores = {
    "Aisha": 95,
    "David": 82,
    "Mary": 99,
    "John": 78,
    "Sarah": 65,
    "Paul": 88,
    "Grace": 100,
    "James": 73,
    "Ruth": 84,
    "Daniel": 90,
    "Michael": 67,
    "Esther": 59,
    "Tunde": 48,
    "Ngozi": 34,
    "Chinedu": 27,
    "Hauwa": 72,
    "Ibrahim": 41,
    "Femi": 53,
    "Victoria": 68,
    "Samuel": 38
}

# Grading scale (as comments)
# A: 70 - 100
# B: 60 - 69
# C: 50 - 59
# D: 40 - 49
# E: 30 - 39
# F: 0 - 29

shouldExecute = True
while shouldExecute:
    userName = input("Enter a name (or 'exit' to quit, or 'list' to see all students sorted by score):\n")

    if userName.lower() == "exit":
        print("Goodbye!")
        shouldExecute = False

    elif userName.lower() == "list":
        # Sort students by score, highest first
        sorted_students = sorted(students_scores.items(), key=lambda item: item[1], reverse=True)
        print("\n Students by Score (High to Low):")
        print("-" * 40)
        for name, score in sorted_students:
            if score >= 70:
                grade = "A"
            elif score >= 60:
                grade = "B"
            elif score >= 50:
                grade = "C"
            elif score >= 40:
                grade = "D"
            elif score >= 30:
                grade = "E"
            else:
                grade = "F"
            print(f"{name:12} : {score:3} → Grade {grade}")
        print()  # Blank line for readability
'''
    else:
        # Handle student lookup or addition
        if userName in students_scores:
            userScore = students_scores[userName]
            print(f"{userName}'s score is {userScore}")
        else:
            try:
                userScore = int(input(f"Student {userName} not found. Enter their score: "))
                students_scores[userName] = userScore
                print(f"Added {userName} with score {userScore}")
            except ValueError:
                print("Invalid score! Please enter a number.")
                continue  # Skip grading if input was invalid

        # Grade classification
        if userScore >= 70:
            print(f"Your grade is A")
        elif userScore >= 60:
            print(f"Your grade is B")
        elif userScore >= 50:
            print(f"Your grade is C")
        elif userScore >= 40:
            print(f"Your grade is D")
        elif userScore >= 30:
            print(f"Your grade is E")
        else:
            print(f"Your grade is F")
        print()  # Blank line
'''

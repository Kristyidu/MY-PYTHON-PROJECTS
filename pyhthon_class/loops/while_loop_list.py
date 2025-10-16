'''a = [1,2,3]
print(a)
b = a
b.append(4)
c = a.copy()
print(id(a))
print(id(b))
print(id(c))
print(a)
print(b)
print(c)
'''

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
'''
A: 70 - 100
B: 60-69
c: 50-59
D: 40-49
E: 30-39
F: 0-29

# Start the loop
shouldExecute = True
while shouldExecute:
    userName = input("Enter a name (or 'exit' to quit):\n")

    if userName.lower() == "exit":
        print("Goodbye!")
        shouldExecute = False
    else:
        # Check if the student exists
        if userName in students_scores:
            userScore = students_scores[userName]
            print(f"{userName}'s score is {userScore}")
        else:
            # If not in the list, ask for score
            try:
                userScore = int(input(f"Student {userName} not found. Enter their score: "))
                students_scores[userName] = userScore  # Add new student
                print(f"Added {userName} with score {userScore}")
            except ValueError:
                print("Invalid score! Please enter a number.")
                continue

        # Now classify the grade based on userScore
        if userScore >= 70 and userScore <= 100:
            print(f"Your grade is A")
        elif userScore >= 60 and userScore <= 69:
            print(f"Your grade is B")
        elif userScore >= 50 and userScore <= 59:
            print(f"Your grade is C")
        elif userScore >= 40 and userScore <= 49:
            print(f"Your grade is D")
        elif userScore >= 30 and userScore <= 39:
            print(f"Your grade is E")
        elif userScore >= 0 and userScore <= 29:
            print(f"Your grade is F")
        else:
            print("Invalid score! Score must be between 0 and 100.")

        print() 
  '''  
for k, v in students_scores:
    print(k,v)
print (students_scores.keys(), type(students_scores.keys()))
print(students_scores.items())
for i in students_scores.values():

    print(i)


'''
    userName = input("Enter a name (or 'exit' to quit):\n")

    if userName.lower() == "exit":
        print("Goodbye!")
        break
    else:
        # Check if the student exists
        if userName in students_scores:
            userScore = students_scores[userName]
            print(f"{userName}'s score is {userScore}")
        else:
            # If not in the list, ask for score
            try:
                userScore = int(input(f"Student {userName} not found. Enter their score: "))
                students_scores[userName] = userScore  # Add new student
                print(f"Added {userName} with score {userScore}")
            except ValueError:
                print("Invalid score! Please enter a number.")
                continue

        # Now classify the grade based on userScore
        if userScore >= 70 and userScore <= 100:
            print(f"Your grade is A")
        elif userScore >= 60 and userScore <= 69:
            print(f"Your grade is B")
        elif userScore >= 50 and userScore <= 59:
            print(f"Your grade is C")
        elif userScore >= 40 and userScore <= 49:
            print(f"Your grade is D")
        elif userScore >= 30 and userScore <= 39:
            print(f"Your grade is E")
        elif userScore >= 0 and userScore <= 29:
            print(f"Your grade is F")
        else:
            print("Invalid score! Score must be between 0 and 100.")

        print() 
   ''' 

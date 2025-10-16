'''
correct_pin = 7732
attempts = 0 
shouldExecute = True

while shouldExecute:
    pin_entered = int(input("enter pin"))

    if attempts < 3: 
        if pin_entered == correct_pin:
            print("Access Granted")
            shouldExecute = False
        else:
            print("Access Denied")
    else:
            print("card blocked", attempts)
            shouldExecute = False
    attempts +=1
'''
scores = {"Alice": [80, 90], "Bob": [70, 85], "Charlie": [95]}

shouldExecute = True

while shouldExecute:
    userName = input("Enter your name\n")
    userScore = int(input("Enter score\n"))
    if userName in scores.keys():
        if userScore in  scores.values():
            scores[userName].append(userScore)           
        else:
            scores.update()
            if userName.lower() == "exit":
                print("GoodBye!")
                shouldExecute = False
        
         
            
  

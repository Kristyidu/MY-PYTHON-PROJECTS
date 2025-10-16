'''
users = {
"Joseph": {"isStudent": True},
"Bethel": {"isStudent": False},
"Ben": {"isStudent": True},
}

words = {"cat": "An aminal", "Car": "A vahicle", "Man": "A mammal"}
name = input("Enter your name\n")
if name in users:
    if users[name]["isStudent"]:
        word = input("Your word:\n>>>")
        if word in words:
             print(words[word])
        else:
            print("Word not found")
    else: 
         print("Not a Student")
else: 
    print("user not found")


if "name" in person.keys():
    print(person["name"])
else: 
    print("None") 


for i in range(0, len(person.keys)):
   if person.keys()== "Joseph":
    print(person["name"])
'''
#Create a program that ask a user for his employee ID number, if the number exists, ask him the information he wants to access. If his level reaches the information access level, dsplay the information.
employeeInfo = {
"name" : "JOhn",
"id" : 1,
"isEmployee" : True,
"level": "Mid-level"
}

informationAccess = {
"personal" : "File Data",
"organization" : "company portfolio",
}
employeeId = int(input("Enter your ID number\n"))
if employeeId in employeeInfo:
    if employeeInfo[employeeId]["id"]:
        information = input("Enter the type of information to access:\n>>>")
        if information in informationAccess:
             print(informationAccess[information])
        else:
            print("information not found")
    else: 
         print("Not an employee")
else: 
    print("employee ID not found")



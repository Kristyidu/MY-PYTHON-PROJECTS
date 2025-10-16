'''
accounts = [
	["1001", "Joy", "Savings", 1500], 
	["1002", "David", "Current", 2000], 
	["1003", "Ruth", "Savings", 1000]
]
#accounts.remove(accounts[1])
del accounts[1]
print(accounts)

ruth_account = accounts[1]
name, account_type = ruth_account[1:3]
print(name, account_type)


name, acct_type = accounts[0][1:3]
print(name, acct_type) 
#print(type(accounts))


desk = []
student1 = input("Enter name")
student2 = input("Enter name")

desk.append(student1)
desk.append(student2)
print(desk)
desk.remove(student1)
print(desk)

desk.insert(1, student1)
print(desk)
'''

food = ["Jollof", "Masa", "Garri", "Yam", "Beans"]
#food[0:1] == food[0] == food[-5] == food[-5:-4]
food1, food2, *food3 = food
print()

#you can also do: food=[0:3] =["Eba", "Amala", "Fufu"]
#print(food) will return a new list

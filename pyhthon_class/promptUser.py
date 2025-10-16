'''Prompt user details and show the data type
1. user fullname 
2. user age
user height
user is_married
hobbies
'''
userName = input("Enter your name: \n")
print (type(userName))

userAge = input("Enter your Age: \n")
convert_to_int = int(userAge)
userAge = convert_to_int
print (type(userAge))

userHeight = input("What is your Height? \n")
convert_to_int = float(userHeight)
userHeight = convert_to_int
print (type(userHeight))

is_Married = input("Are you Married? \n")
convert_to_bool = bool(is_Married)
is_Married = convert_to_bool
print (type(is_Married))

hobbies =  input("List your Hobbies: \n")
print (type(hobbies))


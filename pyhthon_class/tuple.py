'''
fruit = ["apple", "orange", "mango"]
print(fruit[100-98])
print(fruit[0**100])
history = []
firstNumber = int(input("Enter firstnumber\n>>>"))
secondNumber = float(input("Enter second number\n>>>"))
total = firstNumber + secondNumber
result = f"{firstNumber}+{secondNumber}={total}"
history.append(result)
print(history)
########################################
bio =("Tom", "1999/9/9")
print(bio)
bio = tuple()    #constructor fuction, is use when you want to convert a data type
firstTuple = ("Dakshka", "football", "1999/9/9")
print(firstTuple)
secondTuple = (1,2,3,)
print(secondTuple)
thirdTuple = (1.0,20.1,100.00)
print(thirdTuple)
fourthTuple = ([],[],[],)
print(fourthTuple)
fifthTuple = ((),(),())
print(fifthTuple)
mixedTuple = ("tom", 12, 20.0, [], (), True,{})
print(mixedTuple)
String,Interger,Float,List,Tuple,Boolean,Object = mixedTuple
print(String,Interger,Float,List,Tuple,Boolean,Object)

culture = [
        ("Ngas","Ngas","bwan","Pusdung", ("funakay","yala")),
        ("Berom","Berom","gote","Zem Berom",("ashui","shou")),
        ("Afizere","Afizere","Tuwon masara","izere day", ("angrari","mavo"))
]
#print second greeting of second tribe

print(culture[1][4][1]) #shou
print(f"the {culture[0][0]} people wear {culture[0][4][0]} and eat {culture[0][2]}")
festival, food, *others = culture[2][3], culture[2][2],culture[2]
# you  equally slice to assign 
festival, food, *others = culture[2][-3:-1], culture[2]

print(festival,food, others)

# Step 1: Convert first tuple to a list
temp_list = list(culture[0])

# Step 2: Modify the element
temp_list[1] = "Mwaghavul"

# Step 3: Convert back to tuple and reassign to culture[0]
culture[0] = tuple(temp_list)
print(culture)


days_of_the_week = ("sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "monday")
print(days_of_the_week)
print(len(days_of_the_week))
'''

bio = {"name": "tom", "name": "jerry", 1:23}
print(bio["name"])


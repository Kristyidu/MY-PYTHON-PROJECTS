#Define 10 variables, 5 with constructor arguments and 5 normal method
'''
first_number = 10
second_number = 20 
third_number = "30"
fourth_number = 40
fifth_number = 20

#constructor function
first_number = int(10)
second_number = int(20)
third_number = int("30")
fourth_number = int(40)
fifth_number = str(20)

print(type(third_number))
print(type(fifth_number))

first_name = ""
print(type(first_name))

first_name = None
print(type(None))

# Numeric data types are int and floats and complex 
first_number = int("10")
second_number = float(10.9)
convert_to_int = int(second_number)
second_number = convert_to_int
third_number = first_number + second_number

print(third_number)

#The answers should be 22 and 14
first_number = 4
second_number = 5
third_number = 2
total = (first_number * second_number) + third_number
print(total)

total = first_number + (second_number * third_number)
print(total)

remainder = first_number % 3
print(remainder)    #remains 1


#The answer of this should give you a 1
first_number = 4 % 2
second_number = float(1*1*1*1*1)
total = first_number + int(second_number)
print(total)

#Exponential in python
result = 2**4+2*(2*2)
print("The answer is ", result)

'''

#Create 9 strings using constructor function, normal and multi-line
#Normal
name = "My name is Christy"
nickName = "KristyIdu"
occupation = "Student"
print(f' {name} {nickName} {occupation} ')

#Constructor function
name = str(111)
nickName = str(True)
Occupation = str(123)


#Multi-line 

name = ''' My name  
is Christy and i like to dance
'''

todo = '''
1. Wake-up
2. Bath
3. Read
'''
print(todo)

days = '''
Another day, 
another struggle
Keep wrokin
'''
print(days)




















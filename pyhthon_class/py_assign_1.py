print('''\n******************************
Question 1
******************************\n''')
'''1. Create two variables:
    -  A  variable  called my_age and set it to  your actual age.
    -  A  variable  called pi and assign it the value 3.14159.
*Step 2*
   Create a new variable called magic_number that is the result of:
   Your my_age multiplied by 3, then add the  pi, and finally take the modulus (%) with 7.
*Step 3*
    Print the value of magic_number and its type.
'''
my_age = 40
pi = 3.14159
magic_number = ((my_age * 3) + pi) % 7 
print(magic_number)
print(type(magic_number))

print('''\n******************************
Question 2
******************************\n''')
'''2. Create a variable called secret_word and set it to "PythonIsAmazing".
* Print the following using slicing and indexing:*
     - The first 6 characters of the string.
     - The last 7 characters using negative indexing.
     - The middle word "Is" using slicing.
     - The string reversed using slicing.
     - Every second character in the string (using step slicing ::2).
'''
secret_word = "PythonIsAmazing"
print (secret_word[0:6])
print (secret_word[-7:])
print (secret_word[-9:-7])
print (secret_word[::-1]) #step from right to left with 1 character
print (secret_word[1::2]) #To print every second character, start at index 1
print (secret_word[::]) # Prints everything

print('''\n******************************
Question 3
******************************\n''')
'''Using the same secret_word:
   - Convert only the first word ("Python") to uppercase and print it.
   - Convert the rest of the string ("IsAmazing") to lowercase and print it.
   - Combine the uppercase and lowercase parts into one new string and print it.
'''
secret_word = "PythonIsAmazing"
to_upper_case = secret_word [0:6].upper()
print (to_upper_case)

to_lower_case = secret_word [6:].lower()
print (to_lower_case)
print (to_upper_case + to_lower_case)

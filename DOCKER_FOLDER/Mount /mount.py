import os 
user_input = input("Enter file name")
file_extension = ".txt"
filename = f"{user_input}{file_extension}"

with open (filename, "+a") as file:
    file.write("hello Kristy")
print(f"{os.getcwd()}")
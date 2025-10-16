import os
password = os.getenv("PASSWORD", "Drone")
if password == "Drone":
    print("=",100)
    print("Correct Password")
else:
    print("=",100)
    print("Incorrect Password")
print(password)
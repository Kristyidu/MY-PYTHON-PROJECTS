employees = {
    1: {
        "name": "John",
        "isEmployee": True,
        "level": "Mid-level"
    },
    2: {
        "name": "Janet",
        "isEmployee": True,
        "level": "Senior"
    },
    3: {
        "name": "Billion",
        "isEmployee": False,
        "level": "Intern"
    }
}

# Information and required access level
informationAccess = {
    "personal": {
        "data": "File Data",
        "required_level": "Mid-level"
    },
    "organization": {
        "data": "Company Portfolio",
        "required_level": "Senior"
    }
}

# Access level hierarchy
level_hierarchy = {
    "Intern": 0,
    "Entry-level": 1,
    "Mid-level": 2,
    "Senior": 3,
    "Admin": 4
}

# Get employee ID

employeeId = int(input("Enter your ID number:\n"))

if employeeId not in employees:
    print("Employee ID not found.")
else:
    employee = employees[employeeId]

    if not employee["isEmployee"]:
        print("Access denied: Not an active employee.")
    else:
        information = input("Enter the type of information to access (personal/organization):\n>>> ")
        if information == "personal":
            info_key = "personal"
        elif information == "organization":
            info_key = "organization"
        else:
            print("Information not found.")
           
        if info_key not in informationAccess:
            print("Information not available.")
        else:
            required_level = informationAccess[info_key]["required_level"]
            user_level = employee["level"]

if level_hierarchy.get(user_level, 0) >= level_hierarchy.get(required_level, 0):
     print(f"Access granted: {informationAccess[info_key]['data']}")
else:
     print(f"Access denied. Required level: {required_level}. Your level: {user_level}.")

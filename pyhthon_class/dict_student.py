'''student = {
"name" : "Tom", 
"dept" : "ComputerSciece", 
"grades" : [{"csc 111" : 90, "maths 111" : 50, "physcs" : 70}],
#"grades" : [{"csc 111" : 90, "maths 111" : 50, "physcs" : 70}], this is a list with one value[0]
#print(f"csc 111 score: ", student["grades"][0]["csc 111"])
"address" : {"city" : "Jos", "town" : "Rayfield", "house_no" : "Pl/Ray/0044"},
"fav_colors" : ["Pink", "Red", "Black", "white"]

#"mat_number" : 
}
print(student)
print(student["name"])
print(student["dept"])
print(f"csc 111 score: ", student["grades"][0]["csc 111"])
print(f"fav color:", student["fav_colors"][2])
print(student.get("name"))
#print(student.get("grades")[0]["csc 111"])
print(student.keys())
print(student.items())# returns both keys and values in a tuple
print("===============updating student data==========================")

student["name"] = "Jerry"
print(student)

student.update({"name": "John"}) 
new_name = {
"surname" : "Ezra",
}
print(new_name)
print(student)
student.update(new_name)
print(student)

print("+++++++++++delete++++++++++delete+++++++++++++++++++++++++")
student["fav_colors"].remove("Red")
print(student)
#print(student[fav_colors]).pop(0)
student.pop("fav_colors")
print(student)

student["address"].pop("city")
print(student)

student.popitem()
print(student)


#del student["name"]
#print(student)
#student.clear()
print("Dict:", student)

print(student["grades"][0].pop("csc 111"))
print(student["grades"])

'''
student_1 = {
"name": "Tom", 
"uni" : "uj", 
"dept": "cs"
}

print("student 1", student_1)
student_2 = student_1.copy()
student_2 = student_1
#student_2["name"] = "kelvin"
print(student_2)
print("student 2", student_2)
print("student 1", student_1)

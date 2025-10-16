
'''
days_of_the_week = ("sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "monday")
print(days_of_the_week)
print(len(days_of_the_week))


set_type = {}
print(type(set_type))
set_type = set()
print(type(set_type))

days_of_the_week = {"sunday","SUNDAY", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "monday", "saturday", "tuesday"}
print(days_of_the_week)
print(len(days_of_the_week))
#SET

my_set = {"John"}
print(type(my_set))

my_set = {12}
print(type(my_set))

my_set = {True}
print(type(my_set))

my_set = {("John", "Faith")}
print(type(my_set))

my_set = {1, "John", True}
print(type(my_set))

my_set = {["Jos", "lagos"]}
print(type(my_set))


booleans = {True, 1, False, 0}
print(len(booleans))
print(booleans)


primary_colors = {"red", "yellow"}
primary_colors.add("blue")
primary_colors.add("purple")
print(primary_colors)

primary_colors.remove("purple")
print(primary_colors)

#primary_colors.remove("green")
#print(primary_colors)

primary_colors.add("purple")
print(primary_colors)

primary_colors.discard("purple")
print(primary_colors)

primary_colors.discard("green")
print(primary_colors)

#primary_colors.clear()
#print(primary_colors)

primary_colors.pop()
print(primary_colors)
'''

student_result = {
"religion" : "christianity",
"gender" : "male",
"matric_number" : "UJ/2004/ss/0989",
"course" : "Social Studies",
"total score" : 70,
"gender" : "female",
"dept" : "social sciences",
}

print(student_result)
student_result["religion"] = "Islam"
print(student_result)
print(student_result["matric_number"])






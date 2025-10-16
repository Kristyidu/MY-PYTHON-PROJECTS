'''
contacts = {
	"Abel" : "09023444888",
	"Cain" : "08100093399", 
	"Moses" : "0945577757",
	"Bethel" : "071888299292",
	"Dorcas" :"09033030030",
	"Dorcas" : "09022777277",
	"Mark" : " ",
	" " : "09087766543",
}
contacts.update({"Abel" : "0609987745"})
print(contacts)
contacts.popitem()
print(contacts)
contacts.pop("Abel")
print(contacts)

contacts.keys()
print(contacts.keys())
contacts.values()
print(contacts.values())

print(len(contacts))
print(type(contacts))

print(contacts["Bethel"])
#print(contacts["ingido"])
print(contacts["Dorcas"])
print(contacts["Mark"])
print(contacts[" "])

trial= {
	True : "True",
	False : "False",
	4.0 : "four",
	4.5 : "fourpoint five",
	10. : "One.ten", 
	(1,2) : "One half",
#	{1,2}: "One and two",
}
print(trial)
print(trial[0])
print(trial[1])

laptop = {
	"Dorcas" : ['a', 'b', 'c', 'd',],
	"Dan" : ['r', 's', 'v',],
	"Ben" : ['o', 'p', 'q',],
}
print(laptop)
laptop["Dorcas"] += ["z"]
laptop["Dorcas"].append("Z")
print(laptop) 
#unpacking a tuple
trial = {"scores" : (1, 2)}
one, two = trial["scores"]
print(one, two)
'''
cart = {}
 
Dan = cart
Dre = cart
Jibril = cart

Dan.update({"Milk" : 3})
Dre.update({"Bread" : 2})
Jibril.update({"Eggs" : 6})
print(cart)
cart.pop("Eggs")
#Dan.pop("Bread")
print(cart)
#cart.clear()
#print(cart)




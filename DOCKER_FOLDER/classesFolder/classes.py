# class RegForm:
#     def _init_(self, firstname): #this is called the constructor. it is used to initialize the object and takes in instance of the class itself called self. Self serves as a placeholder
#         self.firstname = firstname
#         # pass this means to pass the code  when you are not ready to write a code 
# joseph = RegForm("joe")
# # dorcas = RegForm()
# print(joseph.firstname) 
# # print(dorcas.firstname)       

class RegForm:
    amount_expected_to_be_paid = 50_000

    def __init__(self, firstname, lastname, address, amount_paid_by_student): 
        self.firstname = firstname
        self.lastname = lastname
        self.address = address
        self.amount_paid_by_student = amount_paid_by_student
    def details(self):
        return f"firstname: {self.firstname}\n lastname: {self.lastname}\n address: {self.address}\n amount_to_pay: {self.amount_paid_by_student}"

    def greet(self): 
        return f"Welcome to blockfuse labs {self.firstname} {self.lastname}"

    def balance(self):  
        amount_expected_to_be_paid = 50_000  
        return self.amount_expected_to_be_paid - self.amount_paid_by_student  
        
    def balanceCheck (self):
        if self.balance() == 0:
            return "return you have completed payment"
        else:
            return f"you still have a balance of {self.balance()} to pay"
        
joseph = RegForm("Joseph", "Abu", "Jos", 30_000)
dorcas = RegForm("Dorcas", "Tami", "Bauchi", 50_000)

print(joseph.balanceCheck())
print(dorcas.balanceCheck())
# print(joseph.balance())
# # print(joseph.firstname, joseph.lastname, joseph.address, joseph.amount_paid_by_student) 
# # print(dorcas.firstname) 
# print(joseph.details())  
# print()
# print(dorcas.details())
# print()
# print(joseph.greet())
# print(joseph.balance())









# def even_count():
#     number = int(input("enter a number"))
#     if number % 2 == 0:
#         print('{number} is an even number')
#     else:
#         print(f'{number} is an odd number')
# even_count()

# def bio(**myBio):
#     print("we are learning kwargs in python", myBio)
# bio(name ="Joy", age = 12, address = "blockfuse")

# def names (*args):
#     print("My name is xty", args)
# names("john", "william", "charity")    

# using the compter as an example: hp and dell are the object , which is the blue print from the computer(computer is an example of a class). note that an object eg hp, is an instance of a class
# Example 
# regForm(class) 
#      -firstname
#      lastname
#      age
#    amount_paid_by_student
#    amount_expected _to_be_paid = 50k
# dorcas(this is the object) and her information is unique to her 
# class variable can be shared among all the objects that are instance of a class. while those not shared is reffered to as the instance variables(these are variables passed in when you instanciate a variable. they are unque to each object). Note that each object is a separate record
# the convention for creating a CLASS is paschal case eg RegForm

# constructors are called class initializers. the constructor  takes the instance variables and map it to the object. eg def . the constructor runs only once.  
# Example: 
# stud_1 = RegForm("Joseph", "joy", 'jos', 30,000) #30000 is the instance variable of this object
# stud_2 = RegForm("James", "sun", 'jenta', 20,000)
# methods inherits from a class while function can stand on its own


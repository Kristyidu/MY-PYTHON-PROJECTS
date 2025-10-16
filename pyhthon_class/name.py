'''first_name = "Tom"
surname = "Jerry"
print(f"My name is {first_name} {surname}")'''
import time 
print ("1. Open the Micro-wave")
print ("2. Put the rice")
print ("3. set time")

customer = {}
name = input("Enter your name: \n>>>")
customer["name"] = name
time_to_micro_wave =input("Duration: \n>>>")
convert_to_int=float (time_to_micro_wave)
customer["duration"] = convert_to_int
price_to_pay = convert_to_int * 1000
customer["amount"] = price_to_pay
print("You are charged: N", price_to_pay, "only")
print(f"Your Rice will be ready in {convert_to_int} min(s) {name}") 
print ("4. I will let you know when it is ready ....")
print (customer)
minutes_in_seconds =60
time.sleep(convert_to_int * minutes_in_seconds)
print (f"5. Your food is ready {name}")




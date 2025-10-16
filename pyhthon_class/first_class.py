'''# This is my first python script which acts as a micro-wave
import time 
print (
'''***************
Cohort III Micro-wave

****************''')
print ("1. Open the Micro-wave")
print ("2. Put the rice")
print ("3. set time")
time_to_micro_wave =input("Duration: \n")
convert_to_int=int (time_to_micro_wave)
print("Your Rice will be ready in ", convert_to_int) 
print ("4. I will let you know when it is ready ....")
minutes_in_seconds =60
time.sleep(convert_to_int * minutes_in_seconds)
print ("5. Your food is ready.")'''


print ("1. Open the Micro-wave")
print ("2. Put the rice")
print ("3. set time")
username = input("Enter your name:")
time_to_micro_wave =input("Duration: \n")
convert_to_int=int (time_to_micro_wave)
print("Your Rice will be ready in {} min(s) {}", format(convert_to_int, username)) 
print ("4. I will let you know when it is ready ....")
minutes_in_seconds =60
time.sleep(convert_to_int * minutes_in_seconds)
print ("5. Your food is ready.")





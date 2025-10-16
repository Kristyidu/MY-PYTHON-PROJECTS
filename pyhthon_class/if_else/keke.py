'''
fare_per_person = 200
number_of_users = int(input("Enter the number of friends\n"))
user_amount = int(input("Enter amount contributed\n"))

total_fare = int(fare_per_person) * number_of_users
print("total fare is:", total_fare)
fare_contributed = number_of_users * user_amount
print("amount contributed", fare_contributed)

if total_fare < fare_contributed:
	print ("You have more than enough fare")
elif total_fare > fare_contributed:
	print("You do not have enough money for your fare")

first_number = float(input("First Number:"))
second_number = float(input("Second Number:"))
operator = input("Operator(+, -, *)")
match operator:
	case "+": 
		print("Sum", first_number + second_number)
	case "-": 
		print("Result", first_number - second_number
'''
operator = input("oprerator(1, 2, 3, 4, 5, 6, 7)")
match operator:
	case "1":
		print("Sunday")
	case "2": 
		print("Monday")
	case "3":
		print("Tuesday")
	case "4":
		print("Wednesday")
	case "5":
		print("Thursday")


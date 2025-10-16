# This is my bank atm simulation 
print (
'''***************
Bank ATM 

****************''')
print("\n Welcome to the ATM")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. Exit")

bank = input ("Enter bank name: \n")
username = input("Enter your card:")
password = input("Enter your Pin: \n")
convert_to_int = int(password)
password = convert_to_int

print(f"welcome to {bank} bank {username}")
print("Please select an option (1-4): ")
balance = input("Enter 1 to check balance")
to_int = int (1000)
balance = to_int
print (f' your balance is {balance}')

to_exit = input("Press enter to exit")

print (f"Thank you for banking with {bank}")





'''
You try to withdraw money from a Nigerian ATM.
  The ATM has only ₦1000 notes and you have ₦10,000 in your account.
   The machine allows withdrawal only if the amount requested is less than or equa    l to your balance.
  The user enters the amount.
   
   Your  program  should decide:
   Whether to allow the transaction?
   Or deny it with a message: 
   “Insufficient funds or invalid amount”?
'''
#validation
balance = 20000
user_amount = input("Amount to withdraw:\n")
amount = int(user_amount)
if amount <= 0:
	print("Invalid amount")
elif amount % 500 != 0:
	print("Invalid amount to withdraw")
elif amount > balance:
	print("Insufficient funds to withdraw")
elif amount > 10000: 
	print("Daily limit exceeded")
else:
	balance = balance -amount
	print("Transaction details")
	print(f"Debit: {amount}")
	print(f"Balance: {balance}")


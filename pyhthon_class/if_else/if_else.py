'''
Task 2: Smart Restaurant Discount System

You are helping a restaurant in Jos implement an automated discount system for their weekend promo.

The rules are:
1. Customers with a loyalty card get a 10% discount.
2. If the customer's order amount is above 20,000 NGN:
    - Loyalty card holders get an additional 5% discount.
    - Non-loyalty card holders get a free soft drink instead.
3. Students (verified with student ID) get an extra 5% discount on top of whatever they qualify for.

Customer data is stored in a dictionary like this:

#Nested if Statement

customer = {
  "name": "Godiya", 
  "order_amount": 25000, 
  "loyalty_card": False,
  "is_student": False
}

Write a nested if-else block that: 
1. Calculates the final discount or freebie for the customer,
2. Stores the result in a dictionary called order_summary, 
3. Prints o)

customer_discount = 0 
final_discount = 0 
customer_free_item = None
if customer["loyalty_card"]:
	customer_discount += 10
	if customer["order_amount"] > 20000:
		customer_discount +=5
	if customer["is_student"]:
		customer_discount += 5
if not customer["is_student"]:
	free_item = "Fanta"
final_discount = customer["order_amount"] * (customer_discount/10)
print(final_discount)
'''


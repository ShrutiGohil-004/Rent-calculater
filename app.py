import random

rent = int(input("Enter the monthly rent amount: "))
food = int(input("Enter the monthly food expenses:"))
electricity_spend = int(input("Enter the monthly electricity expenses:"))
charge_per_unit = float(input("Enter the charge per unit of electricity:"))
persons = int(input("Enter the number of persons in the room: "))

total_bill = (electricity_spend * charge_per_unit)

output = food + rent + total_bill

print(f"The total monthly expenses per person is: {output / persons}")

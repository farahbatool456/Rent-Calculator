#Input from User:
# food expenses
# rent expenses
# electricity bill of hostel room
# chrge per unit
# per person rent

food_expense = int(input("Enter the amount of food rent: "))
rent_expense = int(input("Enter the amount of rent expense: "))
electricity_bill = int(input("How much electricity used? "))
chrge_per_unit = int(input("Charge per Unit of elec: "))
per_person_rent = int(input("how many person lived in hostel room")) 

total_bill = electricity_bill * chrge_per_unit

output = (food_expense + rent_expense + total_bill ) #person

print(output)
bill = float(input("Enter total bill amount:"))

people = int(input("Enter number of people: "))


share = bill / people

print("Total Bill:", bill)
print("Each person pays:",share)

print(type(bill))
print(type(people))
print(type(share)) 
import sys

print("Petrol pump Billing")

name = sys.argv[1]
fuel = sys.argv[2]
litre = float(sys.argv[3])
price = float(sys.argv[4])

total = price * litre

print("\nFuel bill")
print("Customers Name:", name)
print("Fuel type:", fuel)
print("Quantity:", litre)
print("Price per litre:", price)
print("Total Fuel cost:", total)

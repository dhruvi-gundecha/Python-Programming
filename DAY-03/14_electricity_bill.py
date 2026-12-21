# 05) WAP to accept units consumed and calculate 
# the total bill based on slab rates:
# - First 100 units: ₹5/unit
# - Next 100 units (101–200): ₹7/unit
# - Above 200 units: ₹10/unit
# add fixed meter charge ₹50
units = int(input("enter the units you want : "))

if(units <= 100):
    total_bill = units*5
elif (units <= 200):
    total_bill = (units-100)*7 +(100)*5
else:
    total_bill = (units-100)*7 +(100)*5 + (units-200)*10

total_bill = total_bill+50

print(f"total bill is {total_bill} added with fixxed meter charge's...")
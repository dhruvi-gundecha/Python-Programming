# 10. Simple Interest
# Simple interest is the interest calculated on the original principal amount.

# Formula:

# SI = (P*R*T)/100

# Where:
# - P = Principal amount
# - R = Annual interest rate
# - T = Time in years

p = float(input("Enter principal amount: "))
r = float(input("Enter interest rate: "))
t = float(input("Enter time in years: "))

si = (p * r * t) / 100

print("Simple Interest:", si)
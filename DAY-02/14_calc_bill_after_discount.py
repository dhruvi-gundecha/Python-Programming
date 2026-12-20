price = float(input("enter the price = "))
discount_rate = int(input("enter the discount = "))

discount = (price * discount_rate) / 100

bill = price - discount

print("bill = ",bill)
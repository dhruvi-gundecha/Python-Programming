age = int(input("Enter your age: "))
income = int(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))

if age >= 18 and income >= 25000 and credit_score >= 650:
    print("You are eligible for a loan.")

else:
    print("You are not eligible for a loan.")
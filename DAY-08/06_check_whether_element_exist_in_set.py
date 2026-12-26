numbers = set()

for i in range(1,6):
    numbers.add(i)

print(numbers)

n = int(input("enter the number you want to check if exist or not : "))

if n in numbers:
    print("exist's !....")
else:
    print("not exist's !....")
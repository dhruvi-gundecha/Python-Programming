numbers = set()

for i in range(1,11):
    numbers.add(i)

print(numbers)

n = int(input("enter the number you want to remove  :"))

numbers.remove(n)

print(numbers)

n2 = int(input("enter the next number you want to remove  :"))

numbers.discard(n2)

print(numbers)
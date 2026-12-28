result = input("enter the string you want : ")

frequency = {}

for char in result:

    if char in frequency:
        frequency[char] += 1

    else:
        frequency[char] = 1

print(frequency)
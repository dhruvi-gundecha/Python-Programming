list_a = [1, 2, 3, 4]
list_b = [3, 4, 5, 6]

unique = list(set(list_a) ^ set(list_b))

print(unique)
# Output: [1, 2, 5, 6]
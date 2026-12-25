fruits = ("apple", "orange", "cherry")
item = "orange"

if item in fruits:
    position = fruits.index(item)
    print(f"Found at index: {position}")
else:
    print("Item not in tuple")

# Output: Found at index: 1
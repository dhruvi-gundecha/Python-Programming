# 2.9 Default Arguments
# A default argument is a parameter that already has a value in the function definition.

# If the caller does not provide that argument, Python uses its default value.

def greet(name="Student"):
    print("Hello", name)

greet()
greet("Dhruvi")
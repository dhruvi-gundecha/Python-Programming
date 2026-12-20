# 1. implicit type conversion :

a=10
b=20.13

c = a+b

print(c)
print(type(c))

# 5. Explicit Type Conversion
# Explicit type conversion means manually changing a data type using 
# built-in conversion functions.

# The programmer decides which type to convert into.

# Python provides these important functions:

# Function	Purpose

# int()	    Converts compatible values into integers.
# float()	Converts compatible values into floats.
# str()	    Converts values into strings.
# bool()	Converts values into Boolean values.

# => string to integer 
a = "100"

b = int(a)

print(b)
print(type(b))

# => integer to float 
a = 25

b = float(a)

print(b)
print(type(b))

# float to integer

a = 15.9

b = int(a)

print(b)
print(type(b))

# =>integer to string 

a = 100

b = str(a)

print(b)
print(type(b))
# => with temp var :

a = 10
b = 20

temp = a
a = b
b = temp

print("a = ",a)
print("b = ",b)

# => without temp var :

# Python supports multiple assignment.
a = 10
b = 20

a, b = b, a

print("a =", a)
print("b =", b)
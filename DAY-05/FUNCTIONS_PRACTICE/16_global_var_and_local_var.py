# 2.14 Local and Global Variables
# Local Variable

# A variable created inside a function is generally local to that function.
def show():
    x = 10
    print(x)

show()

# The variable x cannot normally be accessed outside the function.

# Global Variable

# A variable created outside a function is global.
x = 100

def show():
    print(x)

show()
print(x)


# Using the global keyword

# If we want to assign a new value to a global variable from inside a function, we can use global.

x = 10

def change():
    global x
    x = 50

change()

print(x)

# Important: Avoid modifying global variables unnecessarily. 
# Passing values through parameters and returning results is 
# often easier to maintain.
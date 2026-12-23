# 2.12 Variable-Length Arguments – *args
# Sometimes we don't know how many arguments will be passed to a function.

# We use *args to accept a variable number of positional arguments.
# - *args collects extra positional arguments.
# - They are stored in a tuple.
# - The name args is conventional; the * is what matters.
# => print tuple :
def add(*args):
    print(args)
    print(sum(args))

add(10, 20, 30, 40)

# => print value :
def display(*args):
    for value in args:
        print(value)

display(10, 20, 30)
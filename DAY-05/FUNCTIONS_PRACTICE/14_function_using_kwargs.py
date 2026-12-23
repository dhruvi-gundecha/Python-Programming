# 2.13 Variable-Length Keyword Arguments – **kwargs
# **kwargs accepts multiple keyword arguments.

# These are collected into a dictionary.

# Explanation:
# - **kwargs accepts multiple named arguments.
# - They are stored in dictionary format.
# - Each argument has a key and a value.

def student(**kwargs):
    print(kwargs)

student(name="Dhruvi", age=19, course="Python")

def student(**kwargs):
    print(kwargs["name"])
    print(kwargs["course"])

student(name="Dhruvi", course="Python")
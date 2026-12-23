# 2.15 Lambda Functions
# A lambda function is a small anonymous function created using the lambda keyword.

# It can contain any number of parameters but only one expression.
# syntax :
# lambda arguments: expression

square = lambda x: x * x

print(square(5))

# When should we use lambda?
# - For small, simple expressions.
# - When a short function is needed temporarily.
# - With functions such as map(), filter() and sorted().
# For complex logic, use a normal def function.
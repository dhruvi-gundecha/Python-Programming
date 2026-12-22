# 1. What are nested loops?
# A nested loop means placing one loop inside another loop.

# Example:

for i in range(1, 4):

    for j in range(1, 3):
        print(i, j)

# => while loop :
i = 1

while i <= 3:

    j = 1

    while j <= 2:
        print(i, j)
        j += 1

    i += 1
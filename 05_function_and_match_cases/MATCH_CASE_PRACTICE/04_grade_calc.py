total_marks = int(input("Enter the marks: "))

match total_marks:
    case n if 90 <= n <= 100:
        print("Distinction")

    case n if 80 <= n < 90:
        print("First Class")

    case n if 70 <= n < 80:
        print("Second Class")

    case n if 60 <= n < 70:
        print("Pass Class")

    case n if 0 <= n < 60:
        print("Fail")

    case _:
        print("Invalid Marks")

# => in python we can't directly write comparison conditions like 
# total_marks >= 90 as a normal case pattern.
# => we need to use guards (if).
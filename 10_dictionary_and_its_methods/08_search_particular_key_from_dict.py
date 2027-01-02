student = dict()

student = {
    "name" : "dhruvi" ,
    "age" : 19,
    "rollno" : 147,
    "percentage": 98.00
}

print(f"student = {student}")

search_key = input("enter the key you want to search : ")

result = student[search_key]
print(f"result = {result}")
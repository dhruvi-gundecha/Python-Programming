student = dict()

student = {
    "name" : "dhruvi" ,
    "age" : 19,
    "rollno" : 147,
    "percentage": 98.00
}

print(f"student = {student}")

student.update({
    "subject" : ["maths","java","back-end"]
})

print(f"student = {student}")
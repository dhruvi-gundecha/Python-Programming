students = {
    "Dhruvi": 90,
    "kruali": 85,
    "Rahul": 95,
    "Aman": 80
}

highest = max(students, key=students.get)

print("Highest Marks:", students[highest])
print("Student:", highest)
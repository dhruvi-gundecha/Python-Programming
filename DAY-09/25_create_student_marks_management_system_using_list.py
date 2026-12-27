l = list()
i=1
while i<=3:
    name = input("enter your name : ")
    rollno = input("enter your roll no : ")
    percentage = input("enter your percentage : ")

    l.append(list([name,rollno,percentage]))
    i+=1

print("records : ")
for i in range(0,len(l)):
    print(l[i])
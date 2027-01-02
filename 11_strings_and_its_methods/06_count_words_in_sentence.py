word  =0 

string = input("enter the string : ")

for ch in string.lower():
    if ch.isalpha():
        word+=1


print(word)
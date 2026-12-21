user = "admin"
pin = 1234

username = input("enter the user name : ")
password = int(input("enter the pin : "))

if (username == user and password == pin):
    print("login successful...")
else:
    print("invalid username or password...")
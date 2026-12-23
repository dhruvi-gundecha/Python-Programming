def is_palindrome(num):
    ori = num
    rev = 0
    while num >0:
        rem = num%10
        rev = rev*10+rem
        num=num//10     

    if ori == rev:
        print("palindrome number....")
    else:
        print("not alindrome number....")

num = int(input("enter the number : "))

is_palindrome(num)
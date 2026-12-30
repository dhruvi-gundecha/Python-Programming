vowel = 0
consonant = 0

string = input("enter the string : ")

for ch in string.lower():
    if ch in "aeiou":
        vowel += 1
    elif ch.isalpha():
        consonant += 1

print("Vowels:", vowel)
print("Consonants:", consonant)

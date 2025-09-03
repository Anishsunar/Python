# 1. Write a Python program to take a string input and count the number of vowels and consonants.
_string = input("Enter a string.\t")
vowels = ["a","e","i","o","u"]
print("In string ",_string)
countV = 0 
countC = 0
for letters in _string:
    print(letters, end="")
    if letters in vowels:
        print("\t is a vowel.")
        countV+=1
    else:
        print("\t is a consonants.")
        countC+=1
print("There are ",countV,"Vowels.")
print("There are ",countC,"Consonants.")


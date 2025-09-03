# 3. Write a Python function that accepts a string and returns the string with vowels removed.
def removed(String):
    print("Original string: ",String)
    print("After, vowels bring removed.")
    vowels = ["a","e","i","o","u"]
    for letters in String:
        if letters in vowels:
            continue
        else:
            print(letters, end = " ")

_string = input("Enter a string.\t")
removed(_string)
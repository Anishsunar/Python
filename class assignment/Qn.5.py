# 5. Write a Python program that appends user input to a file until the user types "exit".
program = True
while program:
    response = input("Do you want to append or exit: \t").lower()

    if response == "exit":
        program = False
    elif response != "append":
        print("Enter valid  prompt..")
        # program = False 
    else:
        user_input = input("Enter, what you want to add.")
        with open("USER_INPUT.txt","a") as f:
            data = f.write(user_input + "\t") 



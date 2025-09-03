# # # # # f=open("dem0.txt","w")
# # # # # f.write("this is a new line") #overwrites the entire file


# # # # # f = open("demo.txt","a")
# # # # # f.write("this is a new line") #adds to the file

# # # # file = open("demo.txt","w")
# # # # file.write("I will get the visa of USA.123")
# # # # file.close()
# # # # # then append new text
# # # # file = open("demo.txt","a")
# # # # file.write("Then I will go to USA")
# # # # file.close()
# # # # # for writing in next license
# # # # file = open("demo.txt","a")
# # # # file.write("\n Then I will study Data Science.")
# # # # file.close()
# # # with open("practice.txt","w") as f:
# # #     f.write("Hi everyone \n we are learning file i/o")
# with open("practice.txt","r") as f:
#     data = f.read()


# new_data = data.replace("e","#")
# print(new_data)
# with open("practice.txt","w") as f:
#     data = f.write(new_data)
with open("practice.txt","r") as f:
    data=f.read()


    if (data.find("fdsa")!=-1) :
        print("found")
    else:
        print("not found")


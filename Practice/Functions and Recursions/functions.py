# def lengthOfList(List):
#     print(len(List))
#     print("******")


# def printInSingleLine(List):
#     for item in List:
#         print(item,end = " ")
    
#     print("++++++++")
    
    
# def fact(n):
#     fact= 1
#     for number in range(n,0,-1):
#         fact*=number
#     print(fact,sep = "\n")
#     print("__________")
# def USDtoNPR(dollor):
#     dollor *=136
#     print(dollor)
    

# lengthOfList([1,2,3,4,5,6,7,8,9])


# printInSingleLine([1,2,3,4,5,6,7,8,9])


# n=5
# fact(n)
# USDtoNPR(200)
# Home work problem
def oddOrEven(check):
    if(check % 2 ==0):
        print("Even")

    else:
        print("Odd")

number = int(input("enter a number:"))
oddOrEven(number)
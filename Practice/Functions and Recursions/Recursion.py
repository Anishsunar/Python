# #recursive function
# def show(n):
#     if (n==0): #base case--> decide when to stop
#         return
#     print(n)
#     show(n-1)
# show(5)
#sum of first n natural number.
def sum(n):
    
    if(n==0):
        return 0
  
    return sum(n-1) + n

print(sum(5))
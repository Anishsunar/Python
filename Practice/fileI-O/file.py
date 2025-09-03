f=open("demo.txt","r")# if not in same folder need to pass entire path.
data =f.readline()
print(data)
print(type(data))
f.close()
# 4. Write a Python class Rectangle with methods to calculate area and perimeter. Create objects and test them. (OOP)
class Rectangle:
    def area(self,length,width):
        self.length = length
        self.width = width
        return length * width

    def perieter(self,length,width):
        add= self.length + self.width
        return  2*add

Rect = Rectangle()
print(Rect.area(2,3))
print(Rect.perieter(2,3))



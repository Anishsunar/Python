class Student:
    def __init__(self,name,listOfMarks):
        self.name = name
        self.listOfMarks = listOfMarks

    def get_Avg(self):
        avg= 0
        for marks in self.listOfMarks:  
            avg +=marks
        print("Hi," ,self.name, "your GRE score is: ",avg)

S1 = Student("Anish",[165,158])
S1.get_Avg()

S1.name = "Rohan"
S1.get_Avg()

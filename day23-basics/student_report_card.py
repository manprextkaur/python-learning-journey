class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def show(self):
        print(self.name,self.marks)
    def result(self):
        if self.marks>=40:
            print(self.name,"Pass")
        else:
            print(self.name,"Fail")
student1=Student("Aman",80)
student2=Student("Lin",40)
student3=Student("Ram",30)
student1.show()
student1.result()
student2.show()
student2.result()
student3.show()
student3.result()

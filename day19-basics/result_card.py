import marks_tool
marks=[]

for i in range(5):
    mark=int(input("enter your marks"))
    marks.append(mark)
total= marks_tool.find_total(marks)
percentage=marks_tool.find_percentage(total)
grade=marks_tool.find_grade(percentage)
print("Total:",total)
print("Percentage:",percentage,"%")
print("Grade:",grade)
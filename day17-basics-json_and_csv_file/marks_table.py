import csv
no_of_student=int(input("Enter the strength of student in a class"))
students=[]
for i in range(no_of_student):
    name=input("Enter your name:")
    marks=int(input("Enter your marks:"))
    students.append([name,marks])
with open("marks.csv","w", newline="") as file:
    writer=csv.writer(file)
    writer.writerow(["name","marks"])
    for student in students:
        writer.writerow(student)
total=0
rows=0
with open("marks.csv","r") as file:
    reader=csv.reader(file)
    next(reader)
    for row in reader:
        total=total+int(row[1])
        rows=rows+1
average=total/rows
print("total:",total)
print("Average:",average)
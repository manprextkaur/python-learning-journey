import json
name=input("Enter your name:")
Roll_no=int(input("Enter your roll no:"))
marks=int(input("enter your marks:"))
student={"name":name,"roll_no":Roll_no,"marks":marks}
with open ("student.json","w") as file:
    json.dump(student,file)
with open("student.json","r") as file:
    loaded=json.load(file)
    print("Name:",loaded["name"])
    print("Roll_no:",loaded["roll_no"])
    print("marks:",loaded["marks"]/500*100)
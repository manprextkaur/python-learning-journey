names=["Aman","Lin","Min","Carla","Finn"]
marks=[50,90,80,40,30]
pass_count=0
for name,mark in zip(names,marks):
    if mark >=40:
        print(name,mark,"Pass")
        pass_count=pass_count+1
    else:
        print(name,mark,"Fail")
print("how many pass the exam:",pass_count)

students=[
    ("Aman",98),
    ("Nar",76),
    ("Carla",56),
    ("Robin",89),
    ("Muni",56)

]
result=sorted(students,key=lambda x:x[1],reverse=True)
for i in range(len(result)):
    print(i+1,".",result[i][0],"-",result[i][1])
topper=max(students,key=lambda x:x[1])
print("Topper:",topper[0])
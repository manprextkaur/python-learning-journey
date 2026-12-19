marks=[80,90,70,60,40,10]
passing_marks=list(filter(lambda marks: marks>=40,marks))
print("All marks:",marks)
print("Passing marks:",passing_marks)
print("students passed:",len(passing_marks))
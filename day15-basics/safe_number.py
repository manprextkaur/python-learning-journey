while True:
    try:
        age=int(input("Enter the age: "))
        break
    except ValueError:
        print("Please enter correct value ")
print("your age is:",age)

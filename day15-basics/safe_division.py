first_no=int(input("Enter the first number:"))
second_no=int(input("Enter the second number:"))
try:
  answer=first_no/second_no
  print("Answer",answer)
except ZeroDivisionError:
    print( "cannot divide by 0")
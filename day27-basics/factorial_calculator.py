def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
n=int(input("enter your choice number for factorial"))
print("Factorial of",n,"is",factorial(n))
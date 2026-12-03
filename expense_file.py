count=int(input("enter how many expenses:"))
amounts=[]
for i in range(count):
    amount=int(input("enter the amount :"))
    amounts.append(amount)
with open( "expenses.txt","w")as file:
    for amount in amounts:
        file.write(str(amount)+"\n")
total=0
lines=0
with open("expenses.txt","r") as file:
    for line in file:
        total=total+int(line)
        lines=lines+1
average=total/lines
print("Total expenses:", total)
print("Number of expenses:", lines)
print("Average expenses:", average)
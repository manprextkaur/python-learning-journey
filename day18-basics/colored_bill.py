from colorama import Fore,Style,init
init()
amount=int(input("enter your bill amount:"))
paid=input("paid?(yes/no):")
if paid=="yes":
    print(Fore.GREEN+"total bill:"+str(amount)+"rupees"+Style.RESET_ALL)
else:
    print(Fore.RED+"total bill:"+str(amount)+"rupees (Pending)"+Style.RESET_ALL)
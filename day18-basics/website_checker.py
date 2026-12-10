import requests
address=input("Enter your website address:")
answer=requests.get(address)
print("status:",answer.status_code)
if answer.status_code==200:
    print("website is up")
else:
    print("website is down")
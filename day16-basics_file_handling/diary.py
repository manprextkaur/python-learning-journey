lines=[]
for i in range(4):
    line=input(f"enter line{i}:")
    lines.append(line)

with open("diary.txt","w") as file:
    for line in lines:
        file.write(line+"\n")
with open ("diary.txt","r") as file:
            print("your diary says:")
            print(file.read())
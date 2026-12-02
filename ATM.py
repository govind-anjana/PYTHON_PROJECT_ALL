amount=1234
p=0
while p<3:
    p=p+1
    x=int(input("Enter The Amount:"))
    if x==amount:
        print("Transtion Suffesfully")
        break
    else:
        print("Wrong Amount Number")
else:
    print("Amount is Block")
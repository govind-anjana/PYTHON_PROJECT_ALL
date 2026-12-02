us=input("Enter The Chose:")
while us=='1':
    x=int(input("Enter The First Number:")) 
    y=int(input("Enter The Seocond Number:")) 
    if x>y:
        print(x,"is Greate then to",y)
    elif(x<y):
        print(y,"is Greate then to",x)
    else:
        print(x ," And ",y ,"Eval")
else:
    print("Wrong Choice")
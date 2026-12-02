n=int(input("Enter The Value: "))
for i in range(0,n+1):
    for j in range(1,n+1):
        if j<=n-i:
            print("*",end="")
        else:
            print("",end="")
    print()
# for i in range(1,6):
#      for j in range(1,i+1):
#           print("*",end="")
#      print()
  
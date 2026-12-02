import random;
n=10
array=[]
for i in range(n):
    array.append(random.randint(1,20))
print(array)    
array.sort()
print(array) 
sea=int(input("Enter The Search Number:"))
if 0<=sea <len(array):
    value=array[sea]
    print("Value at Index",sea," is ",value)
else:
    print("Index",sea ,"is out Of Range")
    
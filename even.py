import random
array=[]
for i in range(20):
   array.append(random.randint(1,20))
print(array)
print("Even Number :",end=" ")
for c in array:
   if c%2==0:
    print(c,end=' ')
print("\nOdd Number :",end=" ")
for c in array:
   if c%2!=0:
    print(c,end=' ')
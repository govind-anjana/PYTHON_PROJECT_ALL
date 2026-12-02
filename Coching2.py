import random
print("Start Code")

# print(random.randint(1,20))
# x1=""
# # xx=10
# for x in range(0,10):
#     y=str(random.randint(1,10))
#     x1+=y
# print(x1)

a=random.shuffle([11,20,23,45,56])
print(a)
# numbers = [11, 20, 23, 45, 56]
# random.shuffle(numbers) 
# print(numbers)  
# aa=[];
# e1=[]
# o1=[]
# for x in range(1,10):
#     x1=random.randint(1,90);
#     aa.append(x1);
#     if x%2==0:
#         e1.append(x)
#     else:
#         o1.append(x)
    
    
# print("All List:",aa);
# print("Even:",o1);
# print("Odd",e1);

# add = lambda x, y: x + y
# print(add(5, 3)) 

# 

# ss="govind anjana";
# print(*ss)
# print(int(6==6.0)*3+5)

a=["govind","anjana","patel",12,18,25];
aa="";
for i in range(0,6):
    aa+=random.choice("qwertyuiopasdfghjklzxcvbnm1234567890");
print(aa)
in1=input("Enter The capcher:")
if aa==in1:
    print("yes")
else:
    print("no")
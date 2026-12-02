p=int(input("Enter The Staring Numbber:"))
q=int(input("Enter The Ending Numbber:"))
h=[]
for j in range(p,q):
 for i in range(2,j):
    if j%i==0:
        break
 else:
    print(j,end=" ")
    h.append(j)
print()
len=len(h)
mid=len//2
to=h[mid]+h[mid+1]
print(to)





# # x=int(input("Enter The Staring Number:"))
# # y=int(input("Enter The Ending Number:"))
# h=[]
# for j in range(3,33):
#  for i in range(2,j):
#     if j%i==0:
#         break
#  else:
#     print(j,end=" ")
#     h.append(j)
# print()
# mid=len(h)
# go=mid//2
# print(h[go]+h[go-1])

      
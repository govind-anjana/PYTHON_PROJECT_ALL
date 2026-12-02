import sys
print(sys.version_info)
# xa=tuple(1,2,3,4,"govind");
# print(xa._sizeof())
# list=[1,2,3,4,"govind"]
# print()
# my_list = [1, 2, 3, 4, "govind"]
# print(my_list.__sizeof__())

xa = (1, 2, 3, 4)  
# print(xa.__sizeof__())  
# print(xa[0])
# xa[0]=(11);

# xa.append(6)
# xaa=list(xa);
# xaa.append(5);
# xa=tuple(xaa)
# print(xa)

# t=1,2,3,4,5,6,7,8,9;
# for i in range(0,len(t)):
#     print(i."".t.count(i))

t = 1, 2, 3, 4, 5, 6, 7, 8, 9 
# for i in range(0, len(t)):
#     print(i,"found", t.count(i) ,"time")
# t="govinm"
# a=reversed(t)
# print(tuple(a))

# s="govind.js"
# f=s.split(".");
# print("name of File :",f[0])
# print("extension of file:",f[1])

import calendar

# y=int(input("Enter The Year:"));
# m=int(input("Enter The Year:"));

# print(calendar.month(y,m))
# print(calendar.calendar(y))

# from datetime
# import datetime;

# now=datetime.datetime.now()
# print(now.strftime("%d"))
import os
import platform
print(os.path.realpath(__file__))
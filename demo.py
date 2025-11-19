# numbers =[1,-2,3,-4,5,-6,7,-8,9,-10]
# count=0
# for i in numbers:
#     if i>0:
#         count += 1
# print("final count is....",count)


########################################

# n=int(input("enter number:"))
# sum_even=0

# for i in range(1,n+1):
#     if i%2==0:
#         sum_even+=1
# print("sum of even number is :",sum_even)

###########################################

# num=3

# for i in range(1,11):
#     if i==5:
#         continue
#     print(num,"x",i,"=",num*i)

#############################################

# str1=input("enter the string:")
# reverse_str=""

# for i in str1:
#     reverse_str=i+reverse_str

# print(reverse_str)

############################################

# str1=input("enter the string :")

# for i in str1:
#     print(i)
#     if str1.count(i)==1:
#         print("char is :",i)
#         break

##########################################

# num =int(input("enter the number:"))
# factorial=1

# while num>0:
#     factorial=num*factorial
#     num=num-1

# print("factorial:",factorial)
#################################################
# while True:

#     num= int(input("enter the value 1 and 10:"))
#     if 1<= num <=10:
#         print("thanks")
#         break
#     else:
#         print("invalid number")

#################################################

import time

wait_time = 1
max_retry =5
attempts=0

while attempts< max_retry:
    print("attempt", attempts+1,"wait time:",wait_time,)
    time.sleep(wait_time)
    wait_time*= 2
    attempts+=1

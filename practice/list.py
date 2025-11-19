a=[1,2,3,4,5,6]
b=["hello","hi","welcome"]
c=[True,False]
d=[10.20,30.20]

print(a)
print(b)
print(c)
print(d)


print(type(a))
print(type(b))
print(type(c))
print(type(d))

x=[1,2,3]
y=[4,5,6]
z=[0,0,0,0,0,0]
# for i in range (len(x)):
#     z[i]=x[i]+y[i]

# print(z)
counter=0
for i in range (len(x)):
    z[i]=x[i]
    counter+=1
   
for j in range (len(y)):
    z[counter]=y[j]
    counter+=1
print(z)

# a[] =input("enter the list :")

# type of list

# a=[1,2,3,4,5,6,7,8,9,10]

# for i in range (10):
#     print( a[i])

# for i in range(len(a)):
#     print(a[i])

# for i in a:
#     print(i)
a=10
b=20
c=a
a=b
b=c
print(a,b)
print("bye bye")

a=10
b=20
b=b-a
a=a+a
print(a,b)


a,b=b,a
print(a,b)
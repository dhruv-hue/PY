std_data=[[1,2,3,4,5],[0,9,8,7,6]]

# print(std_data[1][3])

# a=[1,2,3,4,5,6,7,8,9,10]
# sum=0
# for i in range (10):
#     print( a[i])
#     sum=sum+a[i]
# print(sum)
# total=0

# for i in range(5):
    # print(std_data[0])
# total= total + std_data[0]

# print(std_data[0])


for i in std_data:
    total=0
    for j in i:
        total=j+total   
    print(total)
a=[1,2,3,4,5,5,6,6]
print(dir(a))

for i in dir(a):
    if '_' not in i:
        print(i)



'''
append
clear
copy
count
extend
index
insert
pop
remove
reverse
sort
'''

# list: python list are containers to store a set of values of any data type.
# list are mutable


a = [1,2,3,4,5,1,1,1,1,1]

print(help(a.append))
a.append(12)
a.append(12)
a.append(13)
a.append(14)
print(a)


#print(help(a.clear))
#a.clear()
#print(a)


#print(help(a.copy))
#a[3] = "ok"
#b = a.copy()
#print(b)
#print(a)


print(help(a.copy))
print(a.count(1))
print(a)


#print(help(a.extend))
#b = a.extend("ljqwneffkjgv")
#print(b)
#print(a)

#print(help(a.index))
#print(a.index(1))
#print(a)

#print(help(a.insert))
#a.insert(3,"bye")
#print(a)
'''
a.pop()
a.pop()
a.pop()
a.pop()
a.pop()
a.pop()
a.pop()
print(a)
'''

#print(help(a.sort))
#a.remove("hii")
#print(a)
a.sort(reverse=True)
#a.reverse()
print(a)


##sum function in python


number=[1,2,3,4,5,6,7]

print(sum(number))


l1=[1,2,3,5,6,"hii"]
l1.sort()
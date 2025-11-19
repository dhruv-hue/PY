a={1,2,3,4,5}

# print(help(a))

# class set(object)
#  |  set(iterable=(), /)
#  |
#  |  Build an unordered collection of unique elements.
#  |
#  |  Methods defined here:

# print(help(dir(set)))

# print(dir(a))

# 'add', 'clear', 'copy', 'difference', 'difference_update', 'discard', 'intersection',
#  'intersection_update', 'isdisjoint', 'issubset', 'issuperset',
#  'pop', 'remove', 'symmetric_difference', 'symmetric_difference_update', 'union', 'update'

# print(help(a.add))

s={1,2,3,4,5,6,7,8,9,10}
print(len(s))

s.remove(8)
print(s)

s.pop()
print(s)

# s.clear()

s1={1,45,6}
s2={7,8,1,78}

print(s1.union(s2)) #returns the both value in sorted manner

print(s1.intersection(s2))

# words={
#     "madad":"help",
#     "hii":"hello",
#     "how":"hiii1"

# }
# word=input("eNTER THE WORD YOU WANT TO MEANING OF :")
# print(words[word])
# s=set()
# n=input("enter number:")
# s.add(int(n))
# n=input("enter number:")
# s.add(int(n))
# n=input("enter number:")
# s.add(int(n))
# n=input("enter number:")
# s.add(int(n))
# n=input("enter number:")
# s.add(int(n))
# n=input("enter number:")
# s.add(int(n))
# n=input("enter number:")
# s.add(int(n))
# n=input("enter number:")
# s.add(int(n))

# print(s)

s= set()
s.add(18)
s.add("18")

print(s)

#add 4 name and lang. in dic...

d={}
 
name =input("enter friends name:")
lang =input("enter lang name:")

d.update({name:lang})

name =input("enter friends name:")
lang =input("enter lang name:")

d.update({name:lang})

name =input("enter friends name:")
lang =input("enter lang name:")

d.update({name:lang})

name =input("enter friends name:")
lang =input("enter lang name:")

d.update({name:lang})

name =input("enter friends name:")
lang =input("enter lang name:")

d.update({name:lang})
print(d)

s={8,7,12,"harry",}


a={"hi":"1",
    "hello":"2",
    "how":"3",
    "welcome":"4"}

# print(dir(a))
# for i in dir(a):
#     if '_' not in i:
#         print(i)


###clear
# copy
# fromkeys
# get
# items
# keys
# pop
# popitem
# setdefault
# update
# values
b={}


####clear function
# a.clear()
# print(a)

# b=a.copy()
# print(b)


# a.items()
# print(a)

# b=a.keys()
# print(b)
# c=a.values()
# print(c)
##get tell us at which index value is stored
# d=a.get("hi")
# print(d)


# U={"car":{"bmw":["m1","m2","m3","m4","m5"],       
#           "audi":["p1","p2","p3","p4","p5"]           }}

# z=U["car"]["bmw"][1]
# print(z)


# a.pop("hi")
# print(a)

# a.popitem()
# print(a)

# a.setdefault("hi","1")
# print(a)

# a.update({"hi" : "hello"})
# print(a)

# a.values

# clear

# a.clear()
# print(a)
# # copy

# b=a.copy()
# print(b)
# fromkeys

# Example 1: Creating a Dictionary with Default Value None

# # Create a list of keys
# keys = ['a', 'b', 'c']

# # Create a dictionary using fromkeys()
# new_dict = dict.fromkeys(keys)

# # Print the new dictionary
# print(new_dict)  # Output: {'a': None, 'b': None, 'c': None}

# Example 2: Creating a Dictionary with a Custom Default Value

# # Create a list of keys
# keys = ['a', 'b', 'c']

# # Create a dictionary using fromkeys() with a custom default value
# new_dict = dict.fromkeys(keys, 0)

# # Print the new dictionary
# print(new_dict)  # Output: {'a': 0, 'b': 0, 'c': 0}

# Example 3: Creating a Dictionary from a Tuple

# # Create a tuple of keys
# keys = ('x', 'y', 'z')

# # Create a dictionary using fromkeys()
# new_dict = dict.fromkeys(keys, 'default')

# # Print the new dictionary
# print(new_dict)  # Output: {'x': 'default', 'y': 'default', 'z': 'default'}

# get

# abc= a.get("hi")
# print(abc)

# my_dict = {'a': 1, 'b': 2, 'c': 3}

# # Get the value of key 'a'
# value = my_dict.get('a')

# items

b=a.items()
print(b)
# keys

c=a.keys()
print(c)
# pop

d= a.pop("hi")
# print(d)
# popitem

# Example 2: Removing Key-Value Pairs Until Empty

# Create a dictionary
my_dict = {'a': 1, 'b': 2, 'c': 3}

# Remove key-value pairs until the dictionary is empty
# while my_dict:
#     item = my_dict.popitem()
#     print(item)

# Output:
# ('c', 3)
# ('b', 2)
# ('a', 1)


# setdefault
# update

# Create a dictionary
my_dict = {'a': 1, 'b': 2}

# Update the dictionary with an iterable of key-value pairs
my_dict.update([('c', 3), ('d', 4)])
print(my_dict)
# values
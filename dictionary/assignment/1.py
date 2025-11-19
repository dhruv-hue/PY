students ={
    1:"raj",
    2:"ravi",
    3:"biitu"
}
print(students)

# print(dir(students))

# for i in dir(students):
#     if '_' not in i:
#         print(i)

# fromkeys

help(dict.fromkeys)

# Example 1: Creating a Dictionary with Default Values

# keys = ['a', 'b', 'c']
# my_dict = dict.fromkeys(keys)
# print(my_dict)  # Output: {'a': None, 'b': None, 'c': None}


# Example 2: Creating a Dictionary with Custom Values

# keys = ['a', 'b', 'c']
# my_dict = dict.fromkeys(keys, 0)
# print(my_dict)  # Output: {'a': 0, 'b': 0, 'c': 0}

# get-- getting a value from A dictionary at particular index 

# my_dict = {'a': 1, 'b': 2, 'c': 3}
# value = my_dict.get('a')
# print(value)  # Output: 1

# items
# keys
# pop
# popitem
# setdefault
# update
# values
import json

# a = [1, 2, 3, 4, 5, "hii"]
a = {"name": "deep", "age": 90}

f = open("jeon1.txt", "r")
d = json.load(f)
print(d)
print(type(d))

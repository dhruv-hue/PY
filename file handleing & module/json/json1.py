import json

# a = [1, 2, 3, 4, 5, "hii"]
a = {"name": "deep", "age": 90}
f = open("jeon1.txt", "w")
a = json.dump(a, f)
print(type(a))

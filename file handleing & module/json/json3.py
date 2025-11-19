import json

# a = [1, 2, 3, 4, 5, "hii"]
a = (1, 2, 3, 4, 5, "hii")
# a = {"name": "deep", "age": 90}

b = json.dumps(a)
print(b)
print(type(b))

c = json.loads(b)
print(c)
print(type(c))

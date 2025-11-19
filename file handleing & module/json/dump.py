import json

data = {'name': 'John', 'age': 30}

# Using dump()
f = open('data.json', 'w')
print(json.dump(data, f))
f.close()

# Using dumps()
json_string = json.dumps(data)
print(json_string)  # Output: {"name": "John", "age": 30}
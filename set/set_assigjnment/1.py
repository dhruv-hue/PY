set={"python","java","sql","c++","html"}
print("courses",set)

set.add("data sciences")
print(set)
set.add("python")
print(set)

set.remove("html")
print(set)

if "java" in set:
    print("java exist in the list ")
else:
    print("java is not exist in the list")
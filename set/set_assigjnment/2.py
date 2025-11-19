set={"python","java","sql","c++","html"}
new_courses={"reactjs","nodejs","sql"}

all_courses=set.union(new_courses)
print("all_courses:",all_courses)


common_courses=set.intersection(new_courses)
print("common_courses",common_courses)
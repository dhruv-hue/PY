employee_id=[101,102,103,101,104,102,105]
unique_id =[]

for id in employee_id:
    if id not in unique_id:
        unique_id.append(id)

print(unique_id)

#####using set method :
unique_id1=set(employee_id)
print(unique_id1)
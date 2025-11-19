a=(1,"ram","comp")

print(dir(a))

for i in dir(a):
    if '_' not in i:
        print(i)

# count
# index

print(help(tuple.index))
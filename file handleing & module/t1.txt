f = open("file4.py", "r")
# print(f.read())
data = f.read()

f1 = open("t1.txt", "w")
f1.write(data)

f.close()
f1.close()

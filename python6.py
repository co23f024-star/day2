# name ="racear"
# for i in name:
#     print(i)

name="racear"
newname =""
for i in name:
    if i not in newname:
        newname += i
print(name)
print(newname)
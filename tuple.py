# mytuple=("prashant","Ashish","Rahul","sandip","komal","ankush","rajesh","")
# print(mytuple)
# print(type(mytuple))

# mytuple[2]="sunil"
# print(mytuple)

# init_tuple =()
# print(init_tuple.len())

# init_tuple_a ='a','b'
# init_tuple_b =('a','b')
# print(id(init_tuple_a))
# print(id(init_tuple_b))
# print(init_tuple_a==init_tuple_b)



# init_tuple_a ='1','2'
# init_tuple_b =('1','2')
# print(init_tuple_a+init_tuple_b)

# init_tuple=('python',)*3
# print(type(init_tuple))

# init_tuple = (1,) *3
# init_tuple[0] = 2
# print(init_tuple)

# init_tuple = ((1,2),)* 7
# print(len(init_tuple[3:8]))

# name=[4,2,5,6,8,2]
# for i in name:
#     print(i)

# A=[4,0,2,5,0,1]
# # B=[4,2,5,1,0,0]
# for i in A:
#     if i == 0:
#         A.remove(i)
#         A.append(i)
# print(A)

# A=[1,2,2,3,4,4,5]
# new =[]
# for i in A:
#     if i not in new:
#         new.append(i)
    
# print(new)

# A=[1,2,3]
# B=[2,3,4]
# C=[3,4,5]
# newlist =[]

# for i in A:
#     if i in B and i in C:
#      print(i)
        

# a = []
# n = int(input("Enter size of array: "))
# for i in range(n):
#     val = int(input("Enter element: "))
#     a.append(val)
# print("Array is: ",a)
# sum = 0
# for i in range(len(a)-1):
#     b=abs(a[i]-a[i+1])
#     sum+=b
# print("Sum of differences is: ",sum)


# for i in range(1,5):
#  if i == 3:
#     continue
#  print(i)
    
# for i in range(1,6):
#     if i ==3:
#      continue 
#     print(i)

# for i in range(5,0,-1):
#      if i ==3:
#       continue 
#      print(i)


# for i, j in zip(range(1,6), range(5,0,-1)):
#     if i == 3 and  j== 3:
#         continue
#     print(i," ",j)
    
    
# a = "prashant*is*a*goodprogrammer"
# newstr=""
# for i in a:
#     if i!="*":
#         newstr = newstr + i
#     else:
#         newstr = i + newstr
# print(newstr) #***prashantisagoodprogrammer
  
# BODMAS      
# a=50
# b=30
# c=20
# d=10
# print((a+b)*c/d)
# print((a-b)*(c/d))
# print(a+(b*c)/d)
    
# x=['A','B','C']
# y=['A','B','C']
# z=[1,2,3,4,]
# print(id(x))
# print(id(y))
# print(id(z))
# print(x==y)
# print(x==z)
# print(x != z)

# a=str(input("enter the first word :"))
# b= str(input("enter the second word :"))
# if sorted(a) == sorted(b):
#     print("anagram")
    
# else:
#     print("not anagram")    

# a=str(input("enter the string: "))
# word= 1
# for i in a:
#     if i==" ":
#         word += 1
# print(word)

#wap a program to return an array where each element is the product of other element 
a =input("enter the values:")


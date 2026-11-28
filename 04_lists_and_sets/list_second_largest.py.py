l=[]
n= int(input("enter the number of element in the list:"))
print("enter the number:")
for i in range(n):
    value= int(input())
    l.append(value)

print(f" the list  is :{l}")
l1= list(sorted(l))    
print(f" the second largest number in the list is :{l1[n-2]}")
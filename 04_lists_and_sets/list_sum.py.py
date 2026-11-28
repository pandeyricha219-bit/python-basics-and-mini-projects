l=[]
sum=0
n= int(input("enter the number of element in the list:"))
print("enter the number:")
for i in range(n):
    value= int(input())
    l.append(value)
    sum = sum + value 

print(f"the list is :{l}")
print(f"the sumn of all the elements present in the list is :{sum}")   
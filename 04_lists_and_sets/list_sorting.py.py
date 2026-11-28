l=[]
n= int(input("enter the number of element in the list:"))
print("enter the number:")
for i in range(n):
    value= int(input())
    l.append(value)
print(f"the list is :{l}")    
for i in range(n):
    for j in range(n-1):
        if l[j]<l[j+1]:
            temp = l[j]
            l[j]= l[j+1]
            l[j+1]= temp
        
print(f" After sorting the list is :{l}")            
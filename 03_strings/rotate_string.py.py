l=[]
n= int(input("enter the number of element in the list:"))
print("enter the number:")
for i in range(n):
    value= int(input())
    l.append(value)
print(f"the list is :{l}")    
x =int(input(" enter position of list to rotate it:"))
#left rotate

for i in range(x):
    first= l[0]
    for j in range (n-1):
        
        l[j] =l[j+1]
    l[n-1]=first 
print(l)
    


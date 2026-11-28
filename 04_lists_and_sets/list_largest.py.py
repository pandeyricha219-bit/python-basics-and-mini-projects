n = int(input("Enter the number of element you want in the list :"))
print (" enter the element of list:")
number=[]
i=0
for i in range(n):
    value= int(input())
    number.append(value)
    

print(f"the list is :{number}")
largest=number[0]
for i in range(1,n):
   if number[i]> largest:
       largest= number[i]
    
print(f" the largest element in the list is :{largest}")  
l=[]
n = int (input(" enter the munber of element in the list:"))
print("Enter the element:")
for i in range(n):
    value = int(input())
    l.append(value)
    
unique_number= list(set(l))  # set is a data type which stores the unique value or removes the duplicate value
print(f"after removing duplicate value list is :{unique_number}")
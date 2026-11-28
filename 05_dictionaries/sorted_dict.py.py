from operator import itemgetter
items= {}
n= int(input("Enter the numbmer of item: "))
for i in range (n):
    item= input("Enter the item: ")
    items[i]= item
print(items)
s= dict(sorted(items.items(), key = itemgetter(1))) # agr 1 ki place me 0 rakhenge to key ke basis pe sorting hogi
print(s) 
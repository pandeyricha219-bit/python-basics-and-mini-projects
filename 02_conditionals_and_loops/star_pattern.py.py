x = int(input(" Enter the number of layer :"))
print("printing the star pattern:")
i=0
y=x+1
for i in range (1,y):
    if i>0:
        print("*"*i)        
        
 # for inverted triangle       
for i in range (1,y):
    if i>0:
        i = y-i
        print("*"*i)
        
        
        

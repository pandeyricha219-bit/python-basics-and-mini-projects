def Max(a,b,c):
    if(a>b and a>c):
        print(a)
    elif (b>a and b>c):
        print(b)
    else:
        print(c)        
print("Enter any three numbers:")
x= int(input())
y= int(input())
z= int(input())
Max(x,y,z)
def factorial(y):
    fact= 1
    for i in range(1,y+1):
       fact =fact*i 
    print(f"factorial of {y} is : {fact}") 
    
x=int (input ("Enter the number to calculate the factorial: ")) 
factorial(x)   
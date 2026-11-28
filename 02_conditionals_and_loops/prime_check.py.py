x = int(input(" Enter the number to check weather the number is prime or not:"))
i=0
y=0
if x <= 1:
    print("The number is not prime.")
for i in range(2, x):
    if ( x%i == 0):
         y=1
         break
    
if y==0:
    print(f" {x} is prime")
else :
    print(f"{x} is not prime ")    
    
       
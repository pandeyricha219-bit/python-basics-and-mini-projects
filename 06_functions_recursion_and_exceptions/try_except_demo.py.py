a = int(input("Enter the number: "))
b= int (input("Enter the number: "))
try:
    c=a/b
    print(c)
except ZeroDivisionError:
    print("can't divide by zero")
except ValueError:
    print("Enter the valid number.")  
else:
    print ("no error")
finally:
    print("Thank you.")  
 
age = int(input("Enter your age: "))
if age < 18:
    raise Exception(" you are under age.")
else:    
    print("Congrates!!, you are eligible to vote .")
    
    
           
    
    
    
number = int (input("enter the number to check it is divisible by 5 or 11:"))
if(number%5==0 and number%11==0 ):
    print(number ,"is divisible by both 5 and 11")       
elif ( number%5 ==0):
    print(number," is divisible by 5")
elif (number%11 ==0):
    print(number," is divisible by 11")
     
else :
    print(number," is neither divisible by 5 nor 11")    
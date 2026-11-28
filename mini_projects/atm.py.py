 
Balance = 10000
count=0
for i in range (3):
    pin= int(input ("Enter the 4 digit pin to login:"))
    
    if pin == 1234:
        for i in range(100):
           n= int(input(" choose & Enter the number: 1. Check balance 2. Deposit 3. Withdraw 4.Exit"))
           if n==1:
                print(f"Account banlance : {Balance} (in rupees)")
            
           elif n==2:
                deposit= int(input("Enter the amount (in rupees) to deposit:") ) 
                Balance = Balance +deposit 
                print(f" total balance :{Balance}")
           
           elif n==3: 
                withdraw = int(input("Enter the amount to withdraw (in rupees):"))  
                if withdraw < Balance :
                    Balance = Balance - withdraw
                    print(f"  {withdraw} Rs successfully withdrawn.") 
                    print(f" total balance :{Balance}")  
                else:
                  print("Insufficient Balance") 
                
           else :
               print(" ------Exit----") 
               break
        
    else :
        
        print("wrong pin.")
        pin= int(input ("Enter the 4 digit pin to login:")) 
        count = count +1
        if count ==3:
            print(" login failed.")
            
    

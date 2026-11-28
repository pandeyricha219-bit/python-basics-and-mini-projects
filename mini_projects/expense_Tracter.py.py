total_amount=0
food=[]
travel=[]
shopping=[]
bills=[]
other=[]
n = 5
while n!=4 :
    n = int (input(" enter the number 1. add  2.view 3. total_Amount 4.Exit"))
    if n==1:
        amount = float(input("Enter the amount"))
        category= input(" enter the category : food,travel,shopping, bills,other ")
        category= category.lower()
        if category == "food":
            food.append(amount)
            total_amount= total_amount + amount
        elif category ==  "travel":
            travel.append(amount)
            total_amount= total_amount +amount
        elif category =="shopping":
            shopping.append(amount)
            total_amount = total_amount +amount
        elif category =="bills":
            bills.append(amount)
            total_amount = total_amount +amount
        else :
            other.append(amount)
            total_amount= total_amount +amount
    elif n==2:
        x=int(input(" enter the number: 1.food   2.travel  3.shopping 4.bills   5.other "))
        if x==1:
            print(f" {food}")
        elif x==2:
            print(f" {travel}")
        elif x==3:
            print(f" {shopping}")
        elif x==4:
            print(f" {bills}")
        else:
            print(f" {other}")
    elif n==3:
        print(f"total amount :{total_amount}")  
    else:
        print("---- program excuted successfully.")
        break          
                    
                
                            
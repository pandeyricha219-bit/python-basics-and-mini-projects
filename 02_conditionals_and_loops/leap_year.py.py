year = int (input( "Enter ther year :"))
if(( year%4==0  and year%100 != 0) or (year%100 ==0 and year %400==0 )) :
    print(" it is an  leap year ")
else :
    print("it is not a leap year")    
    
    
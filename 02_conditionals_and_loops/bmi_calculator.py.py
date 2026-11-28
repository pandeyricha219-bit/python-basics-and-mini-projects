weight = float(input("enter your weight in kg:")) 
height = float(input("enter your height in metre:")) 
BMI= weight/(height**2)
if BMI <= 18.5 :
    print("Under weight")
elif BMI <=24.9 and BMI >18.5:
    print("Normal")  
elif BMI <=29.9 and BMI >25:
    print("over weight")  
else:
    print("obese")  

password = input(" enter thr password of min 8 to 10 character:")
password_length =len(password)
has_upper=False
has_lower = False
has_digit =False
has_special= False
for i in password:
    if i.islower():
        has_lower=True
    elif i.isupper():
        has_upper=True
    elif i.isnumeric():
        has_digit= True
    else :
        has_special=True

if  password_length >=8 and (  (has_digit and has_lower and has_upper and has_special)== True) :
    print("Strong password")         
elif  password_length >=8 and (  (has_digit and has_lower and (has_upper or has_special))== True) : 
    print("password strength is medium")
else :
    print(" weak password")    
string= str(input("Enter the String:"))
var = "".join(reversed(string)) 
# reversed() give the character of string in reverse order to join them we have used .join() 
if string.lower() == var.lower():
      print("palindrome")
else:
    print ("not palindrome")


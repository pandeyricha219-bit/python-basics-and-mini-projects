string1 = input("Enter the first string:")
string2 = input("Enter the second String:")

if sorted(string1) == sorted(string2):
    print("The strings are Anagram.")
else: 
    print("The strings are not Anagram.")     
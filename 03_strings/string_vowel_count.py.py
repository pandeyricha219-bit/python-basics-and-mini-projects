s = (input("Enter the string to count the number of  vowels in it :"))
vowel=0
for i in s :
    if i in "aeiouAEIOU":
        vowel = vowel +1
        
print(f" the number of vowel in te string is :{vowel}")


def count(a):
    vowel=0
    for char in a:
        if (char in " aeiouAEIOU"):
          vowel = vowel + 1
          
    print(f"Number of vowels are :{vowel}")        


string = str(input("Enter any string:"))
count(string)
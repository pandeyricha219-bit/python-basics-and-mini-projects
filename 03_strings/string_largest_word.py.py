s= input("Enter the string:")
words= s.split()
largest=""
for word in words:
    if len(word)>len(largest):
        largest = word
print(f" the largest word is : {largest}")    
print(f"the length of the largest word is :{len(largest)}")    
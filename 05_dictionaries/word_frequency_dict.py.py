sentence = input ("Enter the sentence : ")
words= sentence.split()
frequence ={}
for word in words:
    if word in frequence:
        frequence[word] += 1
    else:
        frequence[word] = 1
            
print(frequence)   

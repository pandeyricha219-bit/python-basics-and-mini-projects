
file = open("richa.txt", "w")
file.write("hello\n")
file.write("my name is richa.\n")
file.close()
file= open("richa.txt","a")
file.write("i am a Btech 2nd year student\n.")
file.close()
file = open("richa.txt","r")
data=file.readlines()
print(data)

file.close()
print(f"Number of lines are : {len(data)}")
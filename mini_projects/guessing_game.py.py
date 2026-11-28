import random
number=0
count=1
print(" WELCOME ! TO THE NUMBER GUESSING !!")
n= int (input(" Enter the level 1. low   2.medium  3.hard :"))
if n==1:
    number =random.randint(1,9)
    guess = int(input("Guess the number in single digit:"))
elif n==2:
    number = random.randint(10,99)
    guess = int(input("Guess the number in two digits:"))
else:
    number = random.randint(100,999)
    guess = int(input("Guess the number in three digits:"))
 
while guess != number:
    count = count+1
    if guess> number:
        print("Too High!!")
    else :
        print("Too Low!!")
    guess = int(input(" Again ,Guess the number :"))
print(f" Correct !! the number is {number}")
print(f" The number of total attempt: {count}")
     
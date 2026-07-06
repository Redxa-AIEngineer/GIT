#Guess Number

import random
number=random.randrange(1,101)
num=int(input("Enter a number:"))

if num>number:
    print("Your number is too high")
elif num<number:
    print("Your number is too low")
else:
    print("You won the game")

print("Computer number:",number)

#Beginner level
#1. User se number lo aur check karo: Positive, Negative, ya Zero.
num=int(input("Enter a number:"))
if num>0:
    print("Positive")
elif num<0:
    print("Negative")
else:
    print("Zero") 

#2. User ki age lo aur batao: Adult (18+) ya Minor.
age=int(input("Enter your age:"))
if age>18:
    print("Adult")
else:
    print("Child")

#3. Do numbers lo aur bada number print karo        
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))

if a>b:
    print("Greater number is:",a)
elif a<b:
    print("Greater number is:",b)
else:
    print("Both numbers are equal")
            

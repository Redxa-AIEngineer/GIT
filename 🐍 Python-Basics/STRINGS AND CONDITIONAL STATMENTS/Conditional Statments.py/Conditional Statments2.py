#Nested loop
age=int(input("Enter you age:"))
nationality=input("Enter you nationality:")

if age>18:
    if(nationality=="Pakistan"):
        print("You are eligible for vote")
    else:
        print("Nationality must be pakistani")
else:
    print("Only adults can vote")


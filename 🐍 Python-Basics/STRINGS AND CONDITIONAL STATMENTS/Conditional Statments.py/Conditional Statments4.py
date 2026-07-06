#Driving License eligibility checker

nationality=input("Enter your nationality:")
 
if nationality=="Pakistan":
    age=int(input("Enter your age:"))  
    if age>=18:  
        print("Your are eligible for driving lisence!")
    else:
        print("Age must be greater than 17!")
else:
    print("Nationality must be Pakistani!")
    



     


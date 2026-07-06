#Banking system

print("----------------------------------------------BANK-SYSTEM--------------------------------------------------")

print("------------------------------------WELCOME TO OUR BANKING SYSTEM-------------------------------------------")


print("-----------------------------------------------MENUE-BAR----------------------------------------------------")

print("1.Current-Balance")
print("2.Deposite-Money")
print("3.Withdraw-Money")
print("4.Transfer-Money")
print("5.Exit")

choice=int(input("Enter your choice (1-5):"))
CurrentBalance=5000
if choice==1:
    print("Your Current Balance is",CurrentBalance)
    
elif choice==2:
    Deposite=int(input("Enter amount that you want to deposit:"))
    print("You deposite",Deposite,"Rs")
    print("Updated Balance:",CurrentBalance+Deposite)
   
elif choice==3:
    Withdraw=int(input("Enter amount that you want to withdraw:"))
    print("You Withdraw :",Withdraw,"Rs")
    print("Your remaining Balance:",CurrentBalance-Withdraw)
    
elif choice == 4:
    account_number = input("Enter account number: ")
    amount = int(input("Enter amount to transfer: "))

    if amount <= CurrentBalance:
        CurrentBalance = CurrentBalance - amount
        print("Rs.", amount, "transferred successfully to account", account_number)
        print("Remaining Balance:", CurrentBalance)
        
        
    else:
        print("Insufficient Balance!")
        
elif choice==5:
    print("Thanks for using our Banking system!")

    


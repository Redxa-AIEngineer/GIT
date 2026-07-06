#Login System

OrignalUsername="Redxa-AIEngineer"
OrignalPassword="Redxa"
Username=input("Enter your Username:")
Password=input("Enter your Password:")

if Username!=OrignalUsername and OrignalPassword!=Password:
    print("Your Username and password is wrong. Plzz check both!")
elif Username==OrignalUsername and Password==OrignalPassword:
    print("You login succesfully!") 
elif Username!=OrignalUsername and Password==OrignalPassword:
    print("Your Username is incorrect!")
elif Username==OrignalUsername and Password!=OrignalPassword:
    print("Your Password is wrong!") 
else:
    print("Error!") 
             




#Python strings are immutable, meaning that any string method you use will always return a new string rather than modifying the original text.
#Note: Every string method in Python does not change the original string instead returns a new  string with the changed attributes.
#Captalize
#capitalize() string ke sirf pehle character ko uppercase karta hai aur baaki tamam letters ko  lowercase kar deta hai.

str="my name is Rida"
print(str.capitalize())

#If you want to make change in orginal string then its impossible because every string method create new string then make changes in this.
#Yahan capitalize() ek nayi string return karta hai, aur hum usse wapas str mein store kar dete hain.
str="my name is Rida"
str=str.capitalize()
print(str)

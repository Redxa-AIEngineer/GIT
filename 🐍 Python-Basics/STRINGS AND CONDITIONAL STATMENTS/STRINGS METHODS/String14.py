#Format
#format() string ke andnr values insert krne ki liye use hotta hai
#string mein hum place holders bana dette hai aur format iss place holder ko value detta hai
name=input()
age=int(input())
country=input()

str="My name is {} and I am {} year old I live in {}".format(name,age,country)
print(str)
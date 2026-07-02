#Join

#join() multiple strings ko ek string mein jorne ke liye use hota hai.

#Syntax
#separator.join(iterable)
#separator = jo cheez beech mein aayegi
#iterable = list, tuple, etc. jisme strings hon

# data = ["Rida", 18, "Pakistan"]

# print(" ".join(data))

#❌ Error

#Kyunki 18 integer hai.

#Sahi:

data = ["Rida", str(18), "Pakistan"]

print(" ".join(data))

#✅ Output:

#Rida 18 Pakistan
#join() = Strings ko jorna

str="Rida","18","Pakistan"
str=" ".join(str)
print(str)

#Isdecimal and Is digits and Is numeric
#isdecimal() = Sirf 0-9
#isdigit() = 0-9 + kuch special digit characters (jaise ²)(Superscript)
#isnumeric()  → Decimal digits + superscripts + fractions + Roman numerals + doosre numeric symbols

str="4325"
str=str.isdecimal()
print(str)
#Aur
str="21²3"
str=str.isdecimal()
print(str)

#Is digits
str="21²3"
str=str.isdigit()
print(str)

#Is numeric
str="%"
str=str.isnumeric()
print(str)

#| Character Type            | isdecimal() | isdigit() | isnumeric() |
#| ------------------------- | ----------- | --------- | ----------- |
#| `0 1 2 3 4 5 6 7 8 9`     | ✅           | ✅         | ✅           |
#| Arabic-Indic digits `١٢٣` | ✅           | ✅         | ✅           |
#| Superscripts `² ³`        | ❌           | ✅         | ✅           |
#| Fractions `½ ¼ ¾`         | ❌           | ❌         | ✅           |
#| Roman numerals `Ⅳ Ⅻ`    | ❌         | ❌          | ✅             |
#| Letters `A B C`           | ❌           | ❌         | ❌           |
#| Symbols `@ # $ %`         | ❌           | ❌         | ❌           |
#| Decimal point `.`         | ❌           | ❌         | ❌           |
#| Minus sign `-`            | ❌           | ❌         | ❌           |
#| Space `" "`               | ❌           | ❌         | ❌           |




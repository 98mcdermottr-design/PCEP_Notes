#1. Below two do the same thing, single quotes and double quotes can be used interchangeably
print("1")
print("Hello World!")
print('Hello World!')
#2. Quotations are needed for string
#3. Calling a function called function invocation or function call
#4. Backslash can be used for a variety of things, e.g continuing the code to a second line
print("4a")
print("Hello \
World!")
# or making the output drop down a line
print("4b")
print("Hello \nWorld!")
#5. Positional arguments, first argument is outputted first, second is second, etc.
#6. Keyword Arguments, there meaning is not dictated by their location, but by a special keyword used to identify them
#7. , combines two string with a space, whereas + combines two string with no space:
print("7")
print(",: Hello,", "World!")
print("+: Hello,"+"World!")
#8. =end"" means the following line of code comes directly after the first line of code
print("8a")
print("Hello, ", end = "")
print("World!")
# what you put between the quotations dictates whats between the two codes of line
print("8b")
print("Hello, ", end = "....................")
print("World!")
# =sep"" seperates multiple strings and places an object between them
print("8c")
print("H", "E", "L", "L", "O", sep = "-")
#9. Strings are basically text, and they always have quotation marks around them
print("9a")
print(type("Hello"))
# integers are essentially numbers with no decimal
print("9b")
print(type(9))
# floating-points are essentially numbers with a decimal, even 0
print("9c")
print(type(9.0))
# Boolean values are just True or False (1 or 0 in numeric representation
print("9d")
print(type(True))
# None means no output, like empty
print("9e")
print(type(None))
# these are all called literals
#10. If using an apostrophe or quotations inside a string, be sure to use one or the other, or use a backslash
print("10")
print("Hello, 'World'!")
print("I've said, Hello, World!")
print('I\'ve already said, Hello, World!')
#11. Look at other screenshot for the binary system and converting binary into numbers
print("11")
print(1 > 2)
#12. Operators: Exponent, *
print("12a")
print(2 * 2)
#Plus, + and Minus, -
print("12b")
print(2 + 2 - 1)
# Multiplaction, *, Division, /, Division of an integer, // (always rounds down to whole integer, always down), and Remainder, %
print("12c")
print(2 * 2)
print(3 / 2)
print(3 // 2)
print(7 % 4)
# this is also the order in which they're calculated, exponents first, then addition and subtraction and then multiplication, division, etc.
# but you can put in parenthesis and it will do the calulations inside the parenthesis first
print("12d")
print(((2 + 5) * 3) - 7)
# exponent is right side binding also, goes from right to left
print("12e")
print(2 * 2 * 3)
# 13. Keywords you can't use for variables:
print(" False\n \
None\n \
True\n \
and\n \
as\n \
assert\n \
break\n \
class\n \
continue\n \
def\n \
del\n \
elif\n \
else\n \
except\n \
finally\n \
for\n \
from\n \
global\n \
if\n \
import\n \
in\n \
is\n \
lambda\n \
nonlocal\n \
not\n \
or\n \
pass\n \
raise\n \
return\n \
try\n \
while\n \
with\n \
yield")
# 14. Set variable value
print("14a")
var = 2
print(var)
# overwrite variable
print("14b")
var = 6
print(var)
# update variable
print("14c")
var += 2
print(var)
# update variabe again
print("14d")
var -= 4 * 2
print(var)
# combine two strings
var = "007"
print("James Bond is " + var)
print("James Bond is", var)
# you can change multiple variables at once
var1, var2, var3 = 1, 2, 3
# 15. The hashtags in front of each of the above lines means the line is a comment, so it won't be part of the output
# 16. input() function to set variable equal to a value inputted when running the code
print("16a")
value = input("Enter whatever you want: ")
print(value)
# convert the inputted value into an integer (or string, float, bool, etc.)
print("16b")
value = int(input("Enter whatever you want: "))
value = float(input("Enter whatever you want: "))
value = str(input("Enter whatever you want: "))
value = bool(input("Enter whatever you want: "))
print(value)

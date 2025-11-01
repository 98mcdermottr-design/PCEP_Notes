# 1.if statement can be == (equal), != (not equal), > (greater than), < (less than), >= (greater than or equal), <= (less than or equal)
print("1")
x = int(input("Enter the number 5: "))
if x == 10:
    print(10)
# else and if, keeps the function going
elif x > 100:
    print(">100")
# nested conditional statements
elif x != 10:
    if x >= 1:
        print(5)
else:
    print("You didn't enter 5")
# 2.Two ways to perform loop, the while method:
print("2a")
counter = 5
while counter > 2:
        print(counter)
        counter -= 1
# and the for method:
# for string
print("2b")
word = "Python"
for letter in word:
        print(letter, end = " ")
# for range (if only one number in range, then starts at 0 and goes up to but not including number)
print("2c")
for i in range(5):
        print(i, end = " ")
# for list
print("2d")
lst = [10, 1, 5, 3, 7]
for item in lst:
        print(item, end = " ")
# 3.Use break to stop loop all together
print("3a")
new_word = "Hello"
for letter in new_word:
        if letter == "l":
            break
        print(letter, end = " ")
# use continue to restart loop on next iteration
print("3b")
new_word = "Hello"
for letter in new_word:
        if letter == "l":
            continue
        print(letter, end = " ")
# 4.Else can be put at the end of the loop, to print something once the loop ends:
print("4a")
n = 0
while n != 3:
    print(n, end = " ")
    n += 1
else:
    print(n, "else")
print("4b")
for i in range(3):
    print(i, end = " ")
else:
    print(i, "else")
# 5.When using range in for loop, you can have three numbers in the range, representing the start, the stop and the step; range(start, stop, step)
print("5")
for i in range(6, 1, -2):
    print(i, end=" ")
# 6.Can also use and, or, and not conditions in if formulae
print("6a")
x = 5
if x == 5 and x > 1:
        print("and")
if x == 6 or x > 1:
        print("or")
print("6b")
y = [4, 3, 10, 2]
if 3 not in y:
        print("not")
# 7.Look at screenshot for bitwise operators
# 8.Create a list, you can have a list within a list
print("8a")
my_list = [0, 1, 2, "x", ["hit", "two", "free"], True]
print(my_list)
# print first item
print(my_list[0])
# print last item
print(my_list[-1])
# change item in list
my_list[0] = "first"
# add new item a certain point in list
my_list.insert(1, "second")
# add new item to end of list
my_list.append("last")
# delete item in list
del my_list[2]
# delete whole list
new_list = ["where", "hello"]
del new_list
# find the length of the list
print("8b")
print(len(my_list))
print(my_list)
#print each item in list
print("8c")
for i in my_list:
        print(i)
# 9.To sort a list from smallest to largest
print("9a")
lst = [5, 2, 1, 7, 3]
lst.sort()
print(lst)
# to reverse a list
print("9b")
lst = [5, 2, 1, 7, 3]
lst.reverse()
print(lst)
# 10.If you set a list equal to a new variable name, they become the same list so changing one affects the other
print("10a")
colors = ["green", "red", "orange", "yellow", "blue"]
print(colors)
colors_1 = colors
del colors_1[4]
print(colors)
# copy the list, but the two lists are not connected
colors_2 = colors[:]
print(colors_2)
# take portions of the list, takes up to but not including
colors_3 = colors[1:-1]
print(colors_3)
colors_4 = colors[2:]
# delete portion of the list, deletes up to but not including
print(colors)
del colors[2:3]
print(colors)
# check if items in list
print("A" in colors)
print("A" not in colors)
print("green" in colors)
# 11.To create a random list, use a loop:
list = [i ** 3 for i in range(4)]
print(list)
# you can do the same for a multidimensional array, which is essentially lists within lists
board = [[i for i in range(8)] for j in range(2)]
print(board)
# can also use the below approach:
board_1 = []
for i in range(2):
    row = [num for num in range(8)]
    board_1.append(row)
print(board_1)
# to access an item in a list within a list
print(board[1][3])
# to print each item in the array
for i in board:
    for j in i:
        print(j)

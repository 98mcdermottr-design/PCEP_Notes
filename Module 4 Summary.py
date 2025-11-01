#1. Define a function
print("1")
def basic():
    print("Hello!")
# call function
basic()
#2. Define a function that takes arguments
print("2a")
def cartoon(name):
    print("Hello", name)
name = "Tom"
cartoon(name)
cartoon("Jerry")
# Define a function that takes multiple arguments
print("2b")
def fav(name_1, name_2):
    print("Hello", name_1, "and",  name_2)
fav("Tom", "Jerry")
# position argument passing: arguments pass in order
print("2c")
fav("Tom", "Jerry")
# keyword argument passing: arguments pass based on keyword assignment
print("2d")
fav(name_2 = "Jerry", name_1 = "Tom")
# keyword arguments can follow positional arguments, but not vice versa. The below works:
fav("Tom", name_2 = "Jerry")
#but the below doesn't work (in comments so code doesn't produce errors)
#fav(name_1 = "Tom", "Jerry")
#3. Using return tells the function what to output
print("3a")
def multiply(a, b):
    return a * b
print(multiply(3, 4))
# return doesn't mean there's a single output though:
print("3b")
def wishes():
    print("My Wishes")
    return "Happy Birthday"
wishes()
print(wishes())
#4. A variable that exists outside the function exists inside the function(but it can be overwritten in the function)
print("4a")
var = 2
def mult_by_var(x):
    return x * var
print(mult_by_var(7))
# A variable that exists inside the function doesn't exist outside the function, won't show this, as it causes NameError
# But if you put global in front of variable then it exists outside the function
print("4b")
def return_var():
    global var
    var = 5
    return var
print(return_var())
print(var)
#5. A tuple is an immutable list (cannot be modified)
print("5a")
my_tuple = (1, 2, True, "a string", (3, 4), [5, 6], None)
print(my_tuple)
print(my_tuple[2])
# you can also create an empty tuple
print("5b")
empty_tuple = ()
print(type(empty_tuple))
# or a one element tuple (needs to have comma)(also doesn't need brackets, but still a tuple
one_elem_tuple_1 = ("one", )
one_elem_tuple_2 = "one",
# tuples can't be modified, but can be deleted
my_tuple = 1, 2, 3, 
del my_tuple
# just like a lst, you can search loop through the items and print them
print("5c")
tuple_1 = (1, 2, 3, 4, 5)
for elem in tuple_1:
    print(elem)
# you can check if a certain item is in a tuple
print("5d")
tuple_2 = (5, 6, 7, 8, 9)
print(5 in tuple_2)
print(5 not in tuple_2)
# you can check the length of a tuple
print(len(tuple_2))
# you can combine tuples
tuple_4 = tuple_1 + tuple_2
tuple_5 = tuple_2 * 2
print(tuple_4)
print(tuple_5)
# a list can be converted into a tuple and a tuple can be converted into a list
print("5e")
my_list = [2, 4, 6]
print(type(my_list))
my_tup = tuple(my_list)
print(type(my_tup))
my_tuple = (1, 2, 3)
print(type(my_tuple))
my_lst = list(my_tuple)
print(type(my_lst))
#6. Dictionaries work just like a dictionary where you have the first bit, the key and you use this to look up the item in the dictionary
print("6a")
pol_eng_dictionary = {"kwiat": "flower", "woda": "water", "gleba": "soil"}
print(pol_eng_dictionary["gleba"])
# new items can be added to the list
pol_eng_dictionary["zamek"] = "castle"
# then they can be updated
pol_eng_dictionary["zamek"] = "lock"
# then they can be deleted
del pol_eng_dictionary["zamek"]
# another way to add a new key and item is using the update function
pol_eng_dictionary.update({"zamek": "lock"})
# and then you can use the popitem function to delete the last item in the dictionary
pol_eng_dictionary.popitem()
# you can print each key in the dictionary
print("6b")
for key in pol_eng_dictionary:
      print(key)
# you can print each key and item in the dictionary using the items() function
print("6c")
for key, item in pol_eng_dictionary.items():
    print("Pol/Eng ->", key, ":", item)
# check if key in dictionary
print("kwiat" in pol_eng_dictionary)
# copy the dictionary using the copy function
copy_dictionary = pol_eng_dictionary.copy()
# get the length of the dictionary
print(len(pol_eng_dictionary))
# clear the dictionary, so it's a blank dictionary
pol_eng_dictionary.clear()
#delete the entire dictionary
del pol_eng_dictionary
#7. Look at the errors screenshot for a list of errors and their meaning
# use try and except functions to skip certain pieces of code and try other code
while True:
    try:
        number = int(input("Enter an int number: "))
        print(5/number)
        break
    except ValueError:
        print("Wrong value.")
    except ZeroDivisionError:
        print("Sorry. I cannot divide by zero.")
    except:
        print("I don't know what to do...")
# can also have multiple errors in the one except
while True:
    try:
        number = int(input("Enter an int number: "))
        print(5/number)
        break
    except (ValueError, ZeroDivisionError, TypeError, AttributeError, SyntaxError):
        print("Completely fucked it")
    except:
        print("Sorry, something went wrong...")

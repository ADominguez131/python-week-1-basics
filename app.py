print("this thing finally works")
print("Andres Dominguez")

# variables -- way of containing data
name = input(" what is your first name ?") # this asks
# for a string input/ a wprd / string of characters
# input
print("my first name is" + name)
# the plus sign means I am adding a variable into
# the sentence.

last_name = input("what is your last name?")
my_last_name = "your last name" # a string variable 
# a string variable is identified by "" quotation marks
# a string variable is surrounded by a double quotation ""
# or a single quotation ''
# whichever one you use you must be consistent
print("my first name is" + name + "my last name is" + last_name)
# number variables-- integers, floats
# integer - whole number 1,2,3,4,5
# float is decimal 3.14455
prompt = int(input("what is your age?"))
age = 17
# print("my age is" + str(age))
print(f'my age is {age}') # f string
# type conversion is when we convert one
# type to another
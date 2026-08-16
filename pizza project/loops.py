"""
loop is a programming structure that repeats a sequence of instructions until a
specific condition is met.
Types of loops in Python:
1. For loop: used to iterate over a sequence (such as a list, tuple, or string); or
other iterable objects.
2. While loop: repeatedly executes a block of code as long as a 
given condition is true.

Syntax for a for loop in Python is:
for variable in sequence:
    # code to execute for each item in the sequence

Syntax for a while loop in Python is:
while condition:
    # code to execute as long as the condition is true  

parts of a loop:
1. Initialization: setting up any necessary variables before the loop starts.
2. Condition: the expression that is evaluated before each iteration of the loop.
3. Increment/Decrement: updating the loop variables to eventually meet the exit condition.

parts of a for loop:
1. variable -  a temporary name that represents the current name in the sequence .
2. sequence - the collection of items that the loop will iterate over
# """
cars = ["Toyota", "Honda", "Ford", "BMW", "Mercedes"]
# for car in cars:
#     print(car)

# # Write a program that accepts 5 names from the user and stores them in a list, 
# # then prints the names using a for loop.

# create a list name
names = []

# Prompt the user to enter 5 names 
# for i in range(5):
#     name = input("Enter a name: ")
#     names.append(name)

# for name in names:
#     print(name)


# for i in range(5):
#     name = input("Enter a name: ")
#     names.append(name)

# # loop through the name inputs and print them
# for index, name in enumerate(names, start=1):
#     print(f"{index}. {name}")

 
"""
Write a program that accepts ten numbers, then calculates 
and prints the sum of those numbers using a for loop
"""
# list_of_numbers = []

# for i in range(10):
#     number = float(input("Enter a number: "))
#     list_of_numbers.append(number)

# print(f"The sum of all the numbers are: {sum(list_of_numbers)}")

# total = 0

# for i in range(10):
#     number = float(input("Enter a number: "))
#     while not isinstance(number, (float, int)):
#         print("Invalid input, Enter a number")
#     total += number

# print(f"The sum of all the numbers is: {total}")
i = 0
while i < 5:
    i += 1
    print(i)
    # i += 1
# Write a program that takes five user names and print the third name using a while loop.
# 
names = []
i = 1
while i <= 5:
    name = input("Enter a name: ")
    names.append(name)
    i += 1
print(f"The third name is {names[2]}")
    
"""
Infinite Loops
An infinite loop is a loop that never ends.
It continues to execute indefinitely because the exit condition is never met.
Caution: Infinite loops can cause a program to become unresponsive or crash,
so they should be used with care and typically include a break statement
to allow for an exit condition.
Controlling an infinit loop with a break statement:
while True:
    user_input = input("enter 'exit' to stop the loop")
    if user_input.lower() == "exit":
        break

break statement is used to stop the loop when a specific condition is met,
preventing the infinite loop from running indefinitely.
Continue statement is used to skip the current iteration and move to the next
iteartion of the loop.
example of using a continue statement:
for i in range(10):
    if i % 2 ==0 
    continue  # skip the rest of the loop and move to the next iteartion
    print(i) # This will print odd numbers from 0-9
Example of an infinite loop:
while True:
    print("This loop will run forever")

"""
while True:
    user_input = input("enter 'exit' to stop the loop: ")
    if user_input.lower() == "exit":
        break
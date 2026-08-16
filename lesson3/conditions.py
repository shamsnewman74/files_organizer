"""
conditions are used to control the flow of a program based on 
certain conditions.
They allow us to execute different blocks of code 
depending on whether a condition is true or false.

The syntax for an if statement in Python is:
if condition: 
    # code to execute if condition is true
elif another_condition:
    # code to execute if another_condition is true
else:
    # code to execute if all conditions are false
"""
# age = 18
# if age >= 18:
#     print("You are an adult")
# else:
#     print("You are a minor")
# # Example of using multiple conditions
# score = 85
# if score >= 90:
#     print("You got an A")
# elif score >= 80:
#     print("You got a B")
# elif score >= 70:
#     print("You got a C")
# elif score >= 60:
#     print("You got a D")
# else:
#     print("You got an F")
"""
write a program that accepts a user's age and determines if they are an adult, 
and a minor if below 18.
"""
# age = int(input("Enter your age: "))
# if age >= 18:
#     print("You are an adult")
# else:
#     print("You are a minor")

"""
Error handling is the process of anticipating and managing errors 
that may occur during the execution of a program. 
It allows developers to write code that can gracefully handle 
unexpected situations, such as invalid user input, 
file not found errors, or network issues.
In Python, error handling is typically done using try-except blocks.
The syntax for a try-except block is: 
try:
    # code that may raise an error
    # code that may raise an error
except SomeError:
    # code to handle the error
except AnotherError:
    # code to handle another error
else:
    # code to execute if no errors were raised
finally:
    # code to execute regardless of whether an error was raised or not    
"""
# Example of error handling in Python

try:
    age = int(input("Enter your age: "))
    if age >= 18:
        print("You are an adult")
    else:
        print("You are a minor")
except ValueError:
    print("Invalid input: Please enter a valid age as a number")
"""
write a program that accepts a user's '
'gender and displays "You are a male" if the input is "male' and 
"You are a female" if the input is female. If the input is neither 
"male" nor "female", display "Invalid input: Please enter 'male' or 'female'". 
"""
user_gender = input("Enter your gender (male/female): ")
if user_gender == "male":
    print("You are a male")
elif user_gender == "female":
    print("You are a female")
else:
    print("Invalid input: Please enter 'male' or 'female'")
"""
write a program that takes a number and displays the corresponding 
day of the week (1 for Monday, 2 for Tuesday, etc.). 
If the input is  not a valid number between 1 and 7, display "Invalid input:
"""
try:
    day_number = int(input("Enter a number (1-7): "))
    if day_number == 1:
        print("Today is Monday")
    elif day_number == 2:
        print("Today is Tuesday")
    elif day_number == 3:
        print("Today is Wednesday")
    elif day_number == 4:
        print("Today is Thursday")
    elif day_number == 5:
        print("Today is Friday")
    elif day_number == 6:
        print("Today is Saturday") 
    elif day_number == 7:
        print("Today is Sunday")
    else:
        print("Invalid input: Please enter a number between 1 and 7")
except ValueError:
    print("Invalid input: Please enter a valid number between 1 and 7")
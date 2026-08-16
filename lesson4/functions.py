"""
Functions
A function is a block of code that performs a specific task when called or invoked.
It canputs can take inputs, called parameters, and can return an output. 
Functions help to organize code, make it reusable, and improve readability.
In Python, you can define a function using the def keyword, followed by the
function name and parentheses that may include parameters. 
The function body is indented below the function definition.
Example of a simple function:
Python
def greet():
    print("Hello, World!")
greet()  # Output:This will call the function and print "Hello, World!"

Function with parameters:
A parameter is a variable that is used to pass information into a function. 
When you define a function, you can specify parameters in the parentheses. 
When you call the function, you can provide arguments 
that correspond to those parameters.

Example of a function with parameters:
....python
def greet(name):
    print(f"Hello, {name}!")
greet("Alice")  # Output: This will call the function and print Hello, Alice!
"""
# # greet function without parameters
# def greet():
#     print("Hello World!")
# # calling the greet function
# greet()

# # greet function with parameters
# def greet(name):
#     print(f"Hello {name}")

# call the function with any name as an argument
# greet("John Doe")
# greet("Jane Smith")
# greet("Alice Johnson")
# greet("Bob Brown")


# def add(num1, num2):
#     return num1 + num2

# print(add(5, 3))  # Output: 8
"""
Print vs Return in a Function:
In Python, the print() function is used to display output to the console, 
while the return statement is used to send a value back from a function to the caller.
It allows you to capture the result of a function and use it in other parts of your code.
Example of a function that uses return:
def multiply(a, b):
    result = a * b
    return result
product = multiply(4, 5)

Functions with unlimited parameters:
In Python, you can define a function that accepts an unlimited number of parameters using
*args for positional arguments and **kwargs for keyword arguments.
"""
# def multiply(a, b):
#     result = a * b
#     return f"The product of {a} and {b} is {result}"

# results = multiply(4, 5)
# print(results)  
"""
Exercise:
Write a function that accepts two numbers as parameters and returns 
their product

"""
# # # QUESTION 1 ANSWER
# def multiply():
#     a = float(input("Enter the first number: "))
#     b = float(input("Enter the second number: "))
#     result = a * b
#     return f"The product of {a} and {b} is {result}"

# product = multiply()
# print(product)

# # QUESTION 2 ANSWER
# def text_reverse():
#     text = input("Enter a string of characters: ")
#     return text[::-1]
# reversed = text_reverse()
# print(f"The reversed version of your text is {reversed}")

# # QUESTION 3 ANSWER
# def largest_number():
#     number_list = [2,4,6,7,8,5,7,9,21,33]
#     return max(number_list)
# largest = largest_number()
# print(f"The largest number in the list is {largest}")

# # QUESTION 4 ANSWER
# def sorted_order():
#     list_of_strings = ["Kofi", "Damien", "Phillip", "Andrew", "Moses", "Ronaldo", "Barnabas", "Cristiano"]
#     return sorted(list_of_strings)
# sorted_list = sorted_order()
# print(f"The list in alphabetical order is: {sorted_list}")

# # QUESTION 5 ANSWER
# def even_number(): 
#     number = float(input("Enter a number: "))
#     if number % 2 == 0:
#         return True
#     else:
#         return False
# even = even_number()
# print(even)
# # QUESTION 6 ANSWER
# updated_even = []

# def even_list():
#     original_list = [1,2,3,4,5,6,7,8,9,10,11,12,13,14]
#     for num in original_list:
#         if num % 2 == 0:
#             updated_even.append(num)
# updated = even_list()
# print(f"The even numbers from the original list are: {updated_even}")

# # QUESTION 7 ANSWER
# vowels = ("a", "e", "i", "o", "u")
# def number_of_vowels():
#     text = input("Enter any text: ").lower()
#     count = 0
#     for vowel in vowels:
#         if vowel in text:
#             count += 1
#     return count    
# count_vowels = number_of_vowels()
# print(f"The number of vowels in the text are: {count_vowels}")

# # QUESTION 8 ANSWER
# def average_of_list():
#     numbers =[2,3,4,5,7,9,13,18,25]
#     average = sum(numbers) / len(numbers)
#     return average
# final_average = average_of_list()
# print(f"The average of the numbers in the list is: {final_average}")
"""
Functions with unlimited parameters:
In Python, you can define a function that accepts an unlimited number of parameters using
*args for positional arguments and **kwargs for keyword arguments.
"""
def sum_all(*args):
    # initiate a variable total
    total = 0
    for num in args:
        total += num
    # return the total
    return total 
final_results = sum_all(1,2,3,4,5,6,7,8,9,10,11)
print(f"The total of the numbers are: {final_results}")

def print_numbers(n):
    # loop form 1 to n and print each number
    for i in range(1, n + 1):
        print(i)
print_numbers(7)
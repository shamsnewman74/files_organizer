"""
Exercise:
Write a function that accepts two numbers as parameters and returns 
their product

"""
# QUESTION 1 ANSWER
print("QUESTION 1 ANSWER\nMULTIPLICATION")
def multiply():
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    result = a * b
    return f"The product of {a} and {b} is {result}"

product = multiply()
print(product)

# QUESTION 2 ANSWER
print("QUESTION 2 ANSWER\nREVERSE TEXT")
def text_reverse():
    text = input("Enter a string of characters: ")
    return text[::-1]
reversed = text_reverse()
print(f"The reversed version of your text is {reversed}")

# QUESTION 3 ANSWER
print("QUESTION 3 ANSWER\nLARGEST NUMBER IN A LIST")
the_list = []
def largest_number():
    for index, digit in enumerate(range(10), start = 1):
        digit = float(input(f"{index}. Enter a number: "))
        the_list.append(digit)
    return max(the_list)
largest = largest_number()
print(f"The largest number in this list {the_list} is {largest}")

# QUESTION 4 ANSWER
print("QUESTION 4 ANSWER\nARRANGE LIST IN ALPHABETICAL ORDER")
name_list = []
def sorted_order():
    for index in range(1, 11):
        entry = (input(f"{index}. Enter a name: ")).capitalize()
        name_list.append(entry)
    return sorted(name_list)    
sorted_list = sorted_order()
print(f"The list in alphabetical order is: {sorted_list}")

# QUESTION 5 ANSWER
print("QUESTION ANSWER\nEVEN NUMBER TRUE or FALSE")
def even_number(): 
    number = float(input("Enter a number: "))
    if number % 2 == 0:
        return f"{True} {number} is an even number"
    else:
        return f"{False} {number} is not an even number" 
even = even_number()
print(even)
# QUESTION 6 ANSWER
print("QUESTION 6 ANSWER\nEVEN NUMBERS IN A LIST")
updated_even = []
raw_num = []
def even_list():
    for index, number in enumerate(range(10), start = 1):
        number = float(input(f"{index}. Enter a number: "))
        raw_num.append(number)
        if number % 2 == 0:
            updated_even.append(number)
updated = even_list()
print(f"The even numbers from this {raw_num} list are: {updated_even}")

# QUESTION 7 ANSWER
print("QUESTION 7 ANSWER\nVOWELS IN A WORD")
vowels = ("a", "e", "i", "o", "u")
def number_of_vowels():
    text = input("Enter any text: ").lower()
    count = 0
    for vowel in text:
        if vowel in vowels:
            count += 1
    return count

count_vowels = number_of_vowels()
print(f"The number of vowels in the text are: {count_vowels}")

# QUESTION 8 ANSWER
print("QUESTION 8 ANSWER\nAVERAGE OF NUMBERS IN A LIST")
numbers_in_a_list =[]
def average_of_list():
    for index, fig in enumerate(range(9), start = 1):
        fig = float(input(f"{index}. Enter a number: "))
        numbers_in_a_list.append(fig)
        average = sum(numbers_in_a_list) / len(numbers_in_a_list)
    return average
final_average = average_of_list()
print(f"The average of the numbers in this list {numbers_in_a_list} is: {final_average}")
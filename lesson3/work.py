# QUESTION 1 
# Write a program that prints the numbers from 1 to 100. 
# But for multiples of three print "Fizz" instead of the number 
# and for the multiples of five print "Buzz". 
# For numbers which are multiples of both three and 
# five print "FizzBuzz".

# ANSWER
for i in range(100):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

# QUESTION 2 
# Write a program that accepts a number from the user
# and prints the multiplication table for that number up to 10. 

# ANSWER
number = int(input("Enter a number: "))
for i in range(1, 11):
    answer = number * i
    print(f"{number} x {i} = {answer}")

# QUESTION 3
# Write a program that accepts a number and checks if it is a prime number or not. 
# A prime number is a number that is only divisible by 1 and itself.

# ANSWER
number = int(input("Enter a number: "))
if number > 1:
    for i in range(2, number):
        if number % i == 0:
            print(f"{number} is not a prime number")
            break
    else:
        print(f"{number} is a prime number")
elif number <= 1:
    print(f"{number} is not a prime number")


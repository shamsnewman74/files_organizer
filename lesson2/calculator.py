# This is a simple calculator program that takes two numbers and an arithmetic operator as input and returns the result of the operation.   
# The program uses the eval() function to evaluate the expression formed by the two numbers and the operator. The eval() function takes a string as input and evaluates it as a Python expression. In this case, we are using an f-string to format the expression as "{num1} {symbol} {num2}", which will be evaluated by eval() to perform the desired arithmetic operation.  
num1= float(input("First number: "))
num2= float(input("Second number: "))
symbol = input("Enter an arithmetic operator ('+, -, *, /,): ")

result = eval(f"{num1} {symbol} {num2}")

print(result)
loop = input("Do you want to perform another calculation? (yes/no): ")
while loop.lower() == "yes":
    num1= float(input("First number: "))
    num2= float(input("Second number: "))
    symbol = input("Enter an arithmetic operator ('+, -, *, /,): ")

    result = eval(f"{num1} {symbol} {num2}")

    print(result)
    loop = input("Do you want to perform another calculation? (yes/no): ") 
         



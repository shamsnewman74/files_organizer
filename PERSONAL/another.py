# # Write code below 💖

# # I am passionate about software

# print("S S S S     I I I I")
# print("S     S        I")
# print("S              I")
# print(" S S S         I")
# print("      S        I")
# print("      S        I")
# print("S S S S      I I I I")




# # A MESSAGE TO MY FUTURE SELF
# print
# print("15/08/2026")
# print("I am feeling frustrated and motivated to keep going")
# print("I want to be able to build anything with code and hopefully"
# "solve real world problems to help people")
# print("It was tough, rough and muddy; but Allah saw us through")
# print("🔥🔥🔥🔥🔥")
while True:
    try:
        num1 = float(input("Enter a number: "))
    except ValueError:
        print("Enter numbers only")
        continue

    while True:
        operator = input("Enter an operator (+, -, *, /, **(power), %): ")


        if operator in ["+", "-", "*", "/", "**", "%"]:
            break
        print("Invalid. Enter only the specified symbols ('+', '-', " \
                "'*', '/', '**', '%'): ")
    if operator == "%":
        print("result: ", num1 / 100)
        exit()
        
    while True:
        try:
            num2 = float(input("Enter another number: "))
            
            if operator == "/" and num2 == 0:
                print("Error. Cannot divide by zero")
                continue
        except ValueError:
            print("Enter only numbers")
        break
    break    

def simple_calculator(first_num, second_num, symbol):
    if symbol == "+":
        return first_num + second_num
    elif symbol == "-":
        return first_num - second_num
    elif symbol == "*":
        return first_num * second_num
    elif symbol == "/":
        return first_num / second_num
    elif symbol == "**":
        return first_num ** second_num
    else:
        return "Error: Invalid operator"

final = simple_calculator(num1, num2, operator)
print(f"result: {final}")
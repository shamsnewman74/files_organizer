# When we say list in python what does it mean
# Is list considered iterable Yes/No
# If I have a list called a, and a is ["man", "woman", "girl", "boy"] 
# what is the first position of a and what is the index
# what are indexes
# create any list that have 5 items and give the length


# Answers
# 1. Lists in python are a collection of mostly similar items. 
# It saves you the time of having to create multiple containers for these items.
# Lists can be looped through (iterable)
# 2. Yes
# 3. The first position is (man) at index of (0)
# Indexes are numerals used to represent item positions in a list. 
# Indexes always start with 0 to represent the first position in an item.
# user = {"name": "John", "age": 30, "city": "New York", "email": "john@gmail.com"}
# user["ethnicity"] = "African"
# print(user.get("email"))
# print(user.get("ethnicity"))
# length = int(input("Enter the length: "))
# width = int(input("Enter the width: "))

# area = length * width

# print(f"The Area is {area}")
# import math
# print(math)
# x = int(input("Enter a number: "))
# print(f"The Square root of {x} is: {math.sqrt(x)}")

# This is a simple program to ask the user if they want some food and then respond accordingly. It also allows the user to try again if they want to.   
"""
feeback = input("Would you like some food (Y/N): ")

if feeback.upper() == "Y":
        print("Here is some food")
elif feeback.upper() == "N":
        print("Okay, maybe next time")  
else:    
        print("No food for you")   

try_again = input("Would you still like some food (yes/no): ")
# This is a while loop that allows the user to try again if they want to. It checks the user's input and responds accordingly. If the user wants to try again, it will ask them if they want some food again. If they do not want to try again, it will exit the loop and end the program.  
while try_again.lower() == "yes":
    feeback = input("Would you like some food (Y/N): ")
    # This is a nested if statement that checks the user's feedback and try again input to determine the appropriate response. It allows the user to try again if they want to, but also handles the case where they have already had some food or if they do not want any food at all. 
    if feeback.upper() == "Y" and try_again.lower() == "yes":
        print("The food must be really good if you want to try again, here you go") 
    elif feeback.upper() == "N" and try_again.lower() == "yes":
        print("Okay, but you are missing out on some delicious food")
    else:
        print("No food for you")
    try_again = input("Would you still like some food (yes/no): ")

unit = input("Is the temperature in Celsius or Fahrenheit (C/F): ")
temp = float(input("Enter the temperature: "))

if unit.upper() == "C":
    fahrenheit = round((temp * 9/5) + 32, 1)
    print(f"{temp} degrees Celsius is equal to {fahrenheit} °F")    
elif unit.upper() == "F":
    celsius = round((temp - 32) * 5/9, 1)
    print(f"{temp} degrees Fahrenheit is equal to {celsius} °C")
else:
    print(f"{unit} is an invalid unit. Please enter C for Celsius or F for Fahrenheit.")
"""
# num1 = 23
# num2 = 34
# result = "num1 is bigger" if num1 > num2 else "num2 is bigger"
# print(result)  
# print(help(str))
# username = input("Enter a username: ")
# if not username.find(" ") == -1:
#     print("Username cannot contain spaces")
# else:
#     print("username is valid")


"""
country_code = input("Enter a country code: ")
phone_number = input("Enter a phone number: ")

    
contact = f"{country_code}{phone_number}"[4:]
print("Your Phone number is: ", contact)

if country_code == "+233":
    print("You are in Ghana")
else:
    print("You are somewhere else")
# """
# some_number = "1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20"
# some_number1 = some_number.split()

# odd_numbers = (some_number1[2:30:2])
# even_numbers = (some_number1[1:30:2])
# print(odd_numbers)
# print(even_numbers)

# your_favorite_food = input("What is your favorite food (exit or e to exit): ")
# while your_favorite_food.lower() not in ["exit", "e"]:
#     print(f"{your_favorite_food} is a great choice!")
#     your_favorite_food = input("What is your favorite food (exit or e to exit): ")
# print("Goodbye!")
# distance_mi = float(input("What is the distance  from your house in miles:"))
# is_raining = input("Is it raining (True or False): ")
# has_bike = input("Do you have a bike? (True or False): ")
# has_car = input("Do you have a car (True or False): ")
# has_ride_share_app = input("Do you have a ride share app (True or False): ")

# if (is_raining, has_car, has_bike, has_ride_share_app) == "True":
#     answer = True
# elif (is_raining, has_car, has_bike, has_ride_share_app) == "False":
#     answer = False
# else:
#     print("Invalid input. Please enter True or False for the questions.")

#     if not distance_mi:
#         print("Enjoy your stay at home")
#     elif (distance_mi > 6 and (has_car or has_ride_share_app)) == "True":
#         print ("You can use your car or a ride share app to get to your destination")
#     elif (1 < distance_mi <= 6 and has_bike and not is_raining) == "True":
#         print("You can use your bike to get to your destination")
#     elif (distance_mi <= 1 and not is_raining) == "True":
#         print("You can walk to your destination")
#     else:
#         print("Consider using public transportation or staying at home if the weather is bad")
#     try_again = input("Would you like to try again? (yes/no): ") 
# while try_again.lower() == "yes":
#     distance_mi = float(input("What is the distance  from your house in miles:"))
#     is_raining = input("Is it raining (True or False): ")
#     has_bike = input("Do you have a bike? (True or False): ")
#     has_car = input("Do you have a car (True or False): ")
#     has_ride_share_app = input("Do you have a ride share app (True or False): ")

#     if (is_raining, has_car, has_bike, has_ride_share_app) == "True":
#         answer = True
#     elif (is_raining, has_car, has_bike, has_ride_share_app) == "False":
#         answer = False
    
#         if not distance_mi:
#             print("Enjoy your stay at home")
#         elif distance_mi > 6 and (has_car or has_ride_share_app):
#             print ("You can use your car or a ride share app to get to your destination")
#         elif 1 < distance_mi <= 6 and has_bike and not is_raining:
#             print("You can use your bike to get to your destination")
#         elif distance_mi <= 1 and not is_raining:
#             print("You can walk to your destination")
#         else:
#             print("Consider using public transportation or staying")
#         try_again = input("Would you like to try again? (yes/no): ")


def apply_discount(price,  discount):
    if  type(price) not in (int, float):
        return "The price should be a number"
    elif type(discount) not in (int, float):
        return "The discount should be a number"
    elif price <= 0:
        return "The price should be greater than 0"
    elif discount < 0 or discount >100:
        return "The discount should be between 0 and 100"
    else:
        global discount_amount
        discount_amount = price * (discount/100)
        global final_price
        final_price = price - discount_amount
        return final_price

my_discount = apply_discount()
print(f"Your discount amount is: {discount_amount} and your final price is {final_price}")
try_again = input("Would you like to try again? (yes/no): ")
while try_again.lower() == "yes":
    def apply_discount(price = int(input("Enter your price:")), discount = int(input("Enter your discount in %:"))):
        if not isinstance (price, (int or float)):
            return "The price should be a number"
        elif not isinstance(discount, (int or float)):
            return "The discount should be a number"
        elif price <= 0:
            return "The price should be greater than 0"
        elif discount < 0 or discount >100:
            return "The discount should be between 0 and 100"
        else:
            global discount_amount
            discount_amount = price * (discount/100)
            global final_price
            final_price = price - discount_amount
            return final_price
    my_discount = apply_discount(300, 20)
    print(f"Your discount amount is: {discount_amount} and your final price is {final_price}")
    try_again = input("Would you like to try again? (yes/no): ")
"""
Pizza Project
You've been hired by a local pizza restaurant to create a program
that takes customer orders and calculates the total cost of the order. 
The program should allow customers to choose from a variety of pizza sizes 
and topppings.
It should also apply  any applicable discounts and calculate the final price
based on the user's order, work out their final bill.

Small pizza: $15
medium pizza: $20
Large pizza: $25
Add pepperoni for small pizza: +$2
Add pepperoni for medium or large pizza: +$3
Add extra cheese for any size pizza: +$2

Example Input:
What size pizza do you want? = S, M, or L
do you want pepperoni? Y or N
do you want extra cheese? Y or N

Example Output:
Your final bill is: $15
"""

while True:
    print("Welcome to Alhaqq Pizza Deliveries!")
    size = input("What size pizza do you want? S, M, or L: ").upper()
    while size not in ("S", "M", "L"):         
        size = input("Invalid input: Please enter S, M, or L for pizza size: ").upper()
    print(f"You have selected a {size} pizza")

    add_pepperoni = input("Do you want pepperoni? Y or N: ").upper()
    while add_pepperoni not in ("Y", "N"):
        add_pepperoni = input("Invalid input: Please enter Y or N for pepperoni:  ").upper()
    print(f"You have opted for {add_pepperoni} for pepperoni")

    add_extra_cheese = input("Do you want extra cheese? Y or N: ").upper()
    while add_extra_cheese not in ("Y", "N"):
        add_extra_cheese = input("Invalid input: Please enter Y or N for extra cheese: ").upper()
    print(f"You have opted for {add_extra_cheese} for extra cheese")

    bill = 0
    small_pizza = 15
    medium_pizza = 20
    large_pizza = 25
    pepperoni_small = 2 
    pepperoni_medium_large = 3
    extra_cheese = 2

    if size == "S":
        bill += small_pizza
        if add_pepperoni == "Y":
            bill += pepperoni_small
    elif size == "M":
        bill += medium_pizza
        if add_pepperoni == "Y":
            bill += pepperoni_medium_large
    elif size == "L":
        bill += large_pizza
        if add_pepperoni == "Y":
            bill += pepperoni_medium_large

    if add_extra_cheese == "Y":
        bill += extra_cheese
    print(f"Your final bill is: ${bill}")
    order_again = input("Do you want to order again (yes or no): ")
    while order_again not in ("yes", "no"):
        order_again = input("Invalid Input, Please enter 'yes' to order again or 'no' to exit: ")
    if order_again == "no":
        print("Thank you for ordering from from Alhaqq Pizza Deliveries! Goodbye, Have a nice day")
        break
        
        



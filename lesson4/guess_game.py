import random

random_number = random.randint(1, 10)


# initialize the guess variable to 0
guess = 0
# loop until the user guesses the right number 

chances = 5
# Let the user enter their difficulty level
while True:
    try:
        level = int(input("Enter a difficulty level (\n1. for'easy', \n 2. for 'medium',\n 3. for 'hard' ): "))
        if 1 <= level <= 3:
            break
        if level not in (1,2,3):
            print("1. for Easy.\n 2. for Medium.\n 3. for Hard.\n Any other number to exit")
            break
        print("Enter a value between 1 and 3") 
    except ValueError:
        print("Invalid Entry! Enter only a number")
        
        
    # A loop to go through the specified number of levels as long it is within that range
while level <= 3:
    print(f"*****LEVEL {level}*****")
    
    # initialize the starting range of the game as 1; 
    # since the range of every difficulty level starts at 1
    random_number_start_range = 1
    # conditions to skip to a certain range when the program is on a particular level
    if level == 1:
        random_number_end_range = 10 
    elif level == 2:
        random_number_end_range = 30
    elif level == 3:
        random_number_end_range = 50
    # reinitialize the random number variable to provide a random number between 
    # the specified ranges as it corresponds to their various levels
    random_number = random.randint(random_number_start_range, random_number_end_range)
    # A loop to make sure the number of chances reduces when the the guess is wrong
    while chances > 0:
        try:
            guess = int(input(f"Guess a number between {random_number_start_range} and {random_number_end_range}: "))
        # condition to cater for a guess that is not within the specified range in a level
        except ValueError:
            print("Invalid Entry! Enter a number only")
        if guess not in range(random_number_start_range, random_number_end_range + 1):
            print(f"Guess is out of the specified range! Please guess a number between {random_number_start_range} and {random_number_end_range}: ")
            continue


    # check if the guess is too high, too low
        if guess < random_number:
            print("Too low! Try again")
            chances -= 1
            print(f"You have {chances} chances remaining")
        elif guess > random_number:
            print("Too high! Try again")
            chances -= 1
            print(f"You have {chances} chances remaining")
        # An else block to proceed to the next level when the right number is guessed
        # and then automatically resets the chances back to the default number of tries given
        else:
            print("Congratulations! You guessed the number")
            level += 1
            chances = 5
            random_number = random.randint(1, random_number_end_range)
            break
    # check if the number of chances are exhausted and then end the game
    # Also provide the option of restarting the failed level or end if user does not 
    # wish to proceed
    if chances == 0:
        print(f"You ran out of chances. The number was {random_number}. Better luck next time!")
        go_again = input("Would you like to go again (yes or y to go again) or (or any other key to exit): ")
        if go_again.lower() in ("yes", "y"):
            chances = 5
            random_number = random.randint(random_number_start_range, random_number_end_range)
            continue
        else:
            print("Thank you for playing")
            break
    # congratulatory message displayed to the user if all levels are passed
    if level > 3:
        print("You passed all levels! You are incredible\n Thank you for playing\n See you again")
    



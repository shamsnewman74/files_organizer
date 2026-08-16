import random

random_number = random.randint(1, 10)

# initialize the guess variable to 0
guess = 0
# initialize level to 1
level = 1
# initialize guess count to 3
guess_count = 5 
# loop until the user guesses the right number 
while level <= 10:
    print(f"*****LEVEL {level}*****")
    # initialize a start range variable of the level to 1
    start_range = 1
    # An end_range variable of the level * 10 meaning the range of random numbers
    end_range = level * 10

    # a loop to increment the guess count variable till tries run out
    while guess_count > 0:
        guess = int(input(f"Enter a number between {start_range} and {end_range}: "))

        if guess not in range(start_range, end_range + 1):
            print(f"The number should be between {start_range} and {end_range}")
            continue
    # check if the guess is too high, too low or correct
        if guess < random_number:
            print("Too low! Try again")
            guess_count -= 1
            print(f"{guess_count} Tries remaining!")
        elif guess > random_number:
            print("Too high! Try again")
            guess_count -= 1
            print(f"{guess_count} Tries remaining!")
        else:
            print("Congratulations! You guessed the number")
            level += 1
            guess_count = 5
            random_number = random.randint(1, end_range)
            break
        
    if guess_count == 0:
        print(f"Game Over! You ran out of guesses. The number was {random_number}.")
        try_again = input("Would you like to try again ((yes or y to continue) or (n or no to exit): ")
        if try_again.lower() in ("yes, y"):
            guess_count = 5
            random_number = random.randint(1, end_range)
            continue
        else:
            print("Thank you for playing!")
            break
if level > 10:
    print("Awesome! You passed all levels\nCome back again")



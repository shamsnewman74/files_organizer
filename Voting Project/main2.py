"""
You've been tasked with creating a voter registration system for your constituency
The system should keep track of the following information for each registered voter:
- Full Name
- Date Of Birth
- Age
- Address
- ID Number (e.g. Social Security Number or National ID)
The system should also validate that the user is eligible to vote 
(i.e. they must be at least 18 years or older).
By the end of the registration process, the system should display a confirmation message and 
the details of the registered voter.
By the end of the program, the system should display the following:
- Total number of registered voters
- Total number of eligible voters(18 years or older)
- Total number of male voters 
- Total number of female voters 
- Total number of elderly voters (60 years and above).
"""
total_voters = 0
male_voters = 0
female_voters = 0
elderly_voters = 0
while True:
    name = input("Enter voter's name (or 'exit' to finish): ")
    while name == "":
        name = input("Name cannot be empty. Please enter a valid name: ")
    if name.isdigit():
        name = input("Name cannot be a number. Please enter a valid name: ")
    if name.lower() == 'exit':
        break
    try:
        age = int(input("Enter voter's age: "))
    except ValueError:
        age = int(input("Invalid input. Please enter a numeric value for age: "))

    gender = input("Enter voter's gender (M/F): ").upper()
    total_voters += 1
    if age >= 60:
        elderly_voters += 1
    elif 18 <= age <= 35:
        young_voters += 1
    elif age < 18:
        print("Voter must be at least 18 years old to register.")
        total_voters -= 1  # Remove from total if underage
    if gender == 'M':
        male_voters += 1
    elif gender == 'F':
        female_voters += 1

print(f"Total voters: {total_voters}")
print(f"Male voters: {male_voters}")
print(f"Female voters: {female_voters}")
print(f"Elderly voters (60+): {elderly_voters}")
print(f"Young voters (18-35): {young_voters}")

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
import datetime
from datetime import datetime
from datetime import date

total_eligible_voters = 0
male_voters = 0
female_voters = 0
elderly_voters = 0  

voters = []
while True:
    print("********** Welcome to Our Voter Registration System**********")
    full_name = str(input("Enter Full Name: ").split(" "))
    # Full Name Validation
    if full_name.isdigit():
        print("Please enter only alphabets for Full name: ")
        continue
    if len(full_name) < 2:
        print("Invalid Full Name. Please enter at least a first name and last name")
    date_of_birth = input("Enter date of birth  (YYYY-MM-DD): ")
    # Date of Birth Validation
    try:
        year, month, day = map(int, date_of_birth.split("-"))
        # Year Validation
        if 1900 < year > 2024:
            print("Invalid date of birth. Year must be between 1900 and 2024")
            continue
        # Month Validation
        if 1 < month > 12:
            print("Invalid date of birth. Month must be between 1 and 12")
            continue
        # Day Validation
        if 1 < day > 31:
            print("Invalid date of birth. Day must be between 1 and 31 ")
            continue
    except ValueError:
        print("Invalid date of birth format. Please enter in YYYY-MM-DD format")
        continue
    address = input("Enter address: ")
    # Address Validation 
    if not address:
        print("Invalid address. Address cannot be empty")
    # ID number validation format (GHA-123456789-0)
    id_number = input("Enter ID Number: ")
    while True:
        if not id_number.startswith("GHA-") or not id_number.endswith("-0") or len(id_number) != 15:
            id_number = input("Invalid ID number format. Please enter in GHA-xxxxxxxxx-9 format: ")
        # ID Number validation to ensure middle number is numeric
        middle_number = id_number[4:-2]
        if not middle_number.isdigit():
                id_number = input("The figures that comes between ('GHA- and -0') should be numbers: ")
                continue
        break
    # Calculate age
    year
    today = date.today()
    dob = date(year, month, day)
    age = today.year - dob.year
    
    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1
    
    gender = input("Enter the gender ('M' for male and 'F' for female): ").upper()
    while gender not in ("M" , "F"):
        gender = input("Invalid gender entry. Gender should be  ('M' for male and 'F' for female): ").upper()
        continue
    if gender == "M":
        male_voters += 1
    elif gender == "F":
        female_voters += 1
    print(f"User is {age} years old")
    if age >= 60:
        elderly_voters += 1
    if age < 18:
        print("User is not eligible to vote")
        break
    else:
        print("User is eligible to vote")
    confirmation = input("Do you want to register this voter? (yes or y/ no or n): ").lower()
    if confirmation in ("yes", "y"):
        # A dictionary to store voter information
        voter = {
       "Full Name": full_name,
       "Date of Birth": date_of_birth, 
       "Age": age,
       "Gender": gender,
        "Address": address, 
        "ID-Number": id_number     
        }
        # Add the voter information to the list of voters
        voters.append(voter)    
        # Increment the total number of eligible voters to keep track 
        # of the number of voters that have been registered
        total_eligible_voters += 1
        # Display the details of the registered voter. 
        for index, voter in enumerate(voters, start=1):
            print(f"Voter {index}. {voter}")
            voter_number = f"Voter {index}."
        print(f"{voter_number} has successfully been registered")
        # Ask the user if they want to register another voter. 
        # If they enter "yes" or "y", the loop will continue 
        # and allow them to register another voter. 
        # If they enter "no" or "n", the loop will break 
        # and the program will display the final results.
    next_voter = input("Would you like to register another person? (Enter yes or y to proceed or no or n to exit): ").lower()
    if next_voter in ("yes", "y"):
        continue
    else:
        break
    

print(f"Total number of eligible voters are: {total_eligible_voters}.")
print(f"Total number of male voters are: {male_voters}.")
print(f"Total number of female voters are: {female_voters}")
print(f"Total number number of elderly voters are: {elderly_voters}")
print("Details of Registered Voters")
print(voters)
print("**********THANK YOU FOR USING OUR SERVICE**********")
    

    
    
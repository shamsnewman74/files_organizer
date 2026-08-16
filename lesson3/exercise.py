# Number 1
name = "Shamsu Ibrahim"
age = 25
country = "Ghana"
print(f"My name is {name}, I am {age} years old and from {country}")

# Number 2
birth_year = int(input("Enter your birth year: "))
current_year = 2026
age = current_year - birth_year
print(f"You are {age} years old")

# Number 3
my_string = "25"
my_number = int(my_string)
print(my_number)

# Number 4
num1 = 17
num2 = 3
print(num1 % num2)

# Number 5
print("Area of a Rectangle")
length = 10.5
width = 12.5
area = length * width
print(f"The area of the rectangle is: {area}")

# Number 6
name1 = "Ama"
print(f"name1 was: {name1}")
name2 = "Akosua"
print(f"name2 was: {name2}")
var3 = name1
name1 = name2
name2 = var3
print(f"name1 is now: {name1}")
print(f"name2 is now: {name2}")

# Number 7
print("Area of a Circle")
radius = 5
pi = 3.14
area = pi * radius ** 2
print(f"The area of the circle is: {area}")

# Number 8
num = float(input("Enter a number: "))
if num > 0:
    print("The number is positive.")
else:
    print("The number is negative.")

# Number 9
for i in range(1, 11):
    print(i)

# Number 10
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
even_numbers = numbers[1:20:2]
print(even_numbers)

# Number 11
my_list = ["apple", "banana", "cherry", "date", "elderberry"]
print(my_list)

# Number 12
print(my_list[0])  
print(my_list[-1])

# Number 13
my_list.append("mango")
print(my_list)

# Number 14
my_list.remove("date")
print(my_list)

my_list.append("mango")
print(my_list)
my_list.append("apple")
print(my_list)

# Number 15
list_of_numbers = (10, 20, 30, 40, 32, 21, 100, 321, 34)
print(list_of_numbers)
print(max(list_of_numbers))

# Number 16
print(f" Mango appears {my_list.count("mango")} times")
print(f"Apple appears {my_list.count("apple")} times")


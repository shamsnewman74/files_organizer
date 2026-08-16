"""
object-oriented programming (OOP) is a programming paradigm that uses 
objects and classes to structure code. 
It allows for the creation of reusable and modular code, 
making it easier to manage and maintain.
In Python, you can define a class using the class keyword, followed 
by the class name and a colon.

Class: A class is a blueprint for creating objects, and it can contain attributes (variables) 
and methods (functions) that define the behavior of the objects created from the class.
The class can have attributes (variables) and methods (functions) 
that define its behavior.

Object: An object is an instance of a class, and you can create multiple objects.
An object can have its own unique state and behavior,
and it can interact with other objects and classes in the program.

Attributes: Attributes are variables that belong to a class or an object,
and they can be used to store data or state information.

Methods: Methods are functions that belong to a class or an object,
and they can be used to define the behavior of the class or object.
They can manipulate the attributes of the class or object, and they can also 
interact with other methods and objects in the program.
Pillars of OOP:
1. Encapsulation: Encapsulation is the practice of hiding the internal details 
of a class or object and exposing only the necessary information to the outside world.
2. Inheritance: Inheritance is the ability of a class to inherit properties and methods 
from another class, allowing for code reuse and the creation of new classes based
on existing ones.
3. Polymorphism: Polymorphism is the ability of an object to take on many forms,
allowing for the use of a single interface to represent different types of objects.
Example of polymorphism in Python:
class Animal:
    def speak(self):
        pass     
4. Abstraction: Abstraction is the practice of simplifying complex systems by
focusing on the essential features and ignoring the unnecessary details. 
Abstract classes and interfaces are used to achieve abstraction in OOP.
You always have to import the ABC module to use abstraction in Python.
Example of a simple class using abstraction:
c
An example of a simple class:
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says Woof!")

"""
from abc import ABC, abstractmethod
# class Car:
#     # constructor method to initialize the attributes of the class
#     def __init__(self, make, model, year):
#         self.make = make
#         self.model = model
#         self.year = year
#     # method to start the car's engine
#     def start_engine(self):
#         return(f"The {self.year} {self.make} {self.model}'s engine has started.")
#     # method to stop the car's engine
#     def stop_engine(self):
#         return(f"The {self.year} {self.make} {self.model}'s engine has stopped.")

# # creating an object of the Car class
# my_car = Car("Honda", "Civic", 2022)

# # Assessing the attributes of the Car class using the object
# print(f"Car Year '{my_car.year}'.") 
# print(f"Car Make '{my_car.make}'.")
# print(f"Car Model '{my_car.model}'.")

# # calling the methods of the Car class using the object
# print(my_car.start_engine())
# print(my_car.stop_engine())


# class Dog:
#     def __init__(self, name):
#         self.name = name
        
#     def __str__(self):
#         global name
#         return self.name

# d = Dog("Buddy")
# print(d)

# class Waiter():
#     def __init__(self):
#         self.__tables = []
#     def receive_order(self):
#         print("Order received")
#     def take_order(self, table_number):
#         self.__tables.append(table_number)
#         print(f"Order taken for table {self.__tables}.")

# waiter1 = Waiter()
# waiter1.take_order(1)
# waiter1.take_order(2)

class Staff(ABC):
    def __init__(self, name, shift):
        self.name = name
        self.shift = shift

    def start_work(self):
        print(f"{self.name} is starting work on the {self.shift} shift.")

    def stop_work(self):
        print(f"{self.name} is stopping work on the {self.shift} shift.")
    def work(self):
        print(f"{self.name} is working.")
    @abstractmethod
    def experience(self):
        pass

class waiter(Staff):
    def take_order(self):
        print(f"{self.name} is taking orders for tables {self.tables}.")
    def work(self):
        print(f"{self.name} is taking orders.")
    def experience(self):
        print(f"{self.name} has 2 years of experience as a waiter.")

class chef(Staff):
    def specialty(self):
        print(f"{self.name} specializes in {self.specialty} cuisine.")
    def work(self):
        print(f"{self.name} is cooking.")
    

ibrahim = waiter("Ibrahim", "morning")
ibrahim.start_work()

john = waiter("John", "evening")
john.start_work()

kofi = chef("Kofi", "morning")
kofi.start_work()
"""
Data Structures are a way of organizing and storing data in a computer so that
it can be accessed and modified efficiently. 
They are essential for solving complex problems and optimizing algorithms. 
Common data structures include arrays, linked lists, stacks, queues, 
trees, graphs, and hash tables. 
Each data structure has its own advantages and disadvantages, 
and the choice of which one to use depends on the specific requirements of 
the problem being solved.  

LISTS
They are a collection of ordered and mutable elements. 
They are often used to represent a collection of items, 
such as a list of numbers or a list of strings. 
An example of a list in Python is:
my_list = [1, 2, 3, 4, 5]

TUPLES
they are similar to lists, but they are immutable, meaning that 
their elements cannot be changed after they are created. 
They are often used to represent fixed collections of data, 
such as coordinates or RGB color values.    
An example of a tuple in Python is:
my_tuple = (1, 2, 3)

SETS
They are a collection of unique elements that are unordered and mutable. 
They are often used to represent a collection of items 
where duplicates are not allowed, such as a set of unique words in a document. 
An example of a set in Python is:
my_set = {1, 2, 3, 4, 5} 


DICTIONARIES
They are a collection of key-value pairs that are unordered and mutable. 
They are often used to represent a collection of items 
where each item has a unique key, such as a phone book 
or a database of user information.
An example of a dictionary in Python is:
my_dict = {'name': 'Alice', 'age': 30, 'city': 'New York'}


"""
# list_of_fruits = ["apple", "banana", "cherry", "apple", "apple"]
# list_of_fruits.remove("apple")
# print(list_of_fruits.count("apple"))
# print(list_of_fruits) 
# print(list_of_fruits.pop(-1))
"""
List methods:
- append(): adds an element to the end of the list
- pop(): removes and returns the last element of the list
- insert(): adds an element at a specific index
- remove(): removes the first occurrence of a specific element
- sort(): sorts the elements of the list in ascending order
- reverse(): reverses the order of the elements in the list
- clear(): removes all elements from the list
- count(): returns the number of occurrences of a specific element in the list
- index(): returns the index of the first 
    occurrence of a specific element in the list
- extend(): adds all elements of an iterable to the end of the list
- copy(): returns a shallow copy of the list 
- len(): returns the number of elements in the list
- in: checks if an element is present in the list  
"""
# number_1 = int(input("Enter a number: "))
# number_2 = int(input("Enter another number: "))
# result = number_1 + number_2
# print(result)
"""
Tuple helper functions:
- len(): returns the number of elements in the tuple
- in: checks if an element is present in the tuple
- count(): returns the number of occurrences of a specific element in the tuple
- index(): returns the index of the first occurrence of 
    a specific element in the tuple
- max(): returns the largest element in the tuple
- min(): returns the smallest element in the tuple
- sum(): returns the sum of all elements in the tuple (if they are numbers) 
-sorted(): returns a sorted list of the elements in the tuple
- tuple(): converts an iterable to a tuple

slicing: allows you to access a portion of the tuple using a range of indices
- tuple[start:stop:step]: returns a new tuple containing 
the elements from the specified range (start to stop, with an optional step)
- tuple[start:]: returns a new tuple containing the elements 
from the specified start index to the end of the tuple
- tuple[:stop]: returns a new tuple containing the elements 
from the beginning of the tuple to the specified stop index
- tuple[::step]: returns a new tuple containing 
every nth element of the original tuple, where n is the specified step value
- tuple[::-1]: returns a new tuple containing the elements 
of the original tuple in reverse order 
The start index is inclusive, while the stop index is exclusive.
if the stop index is not specified, it defaults to the length of the tuple.
If the start is not specified, it defaults to 0.

"""
# my_tuple = (1, 2, 3, 4, 5, 6)
# print(my_tuple.count(3))
# # index
# print(my_tuple.index(4))

# # min
# print(min(my_tuple))

my_set = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(max(my_set))
print(f" sum of  my set is: {(sum(my_set))}")
print(f" minimum of my set: {min(my_set)}")

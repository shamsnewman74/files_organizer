my_dict = {
    "name": "Shams",
    "age": 29,
    "city": "Accra"
}
my_dict(["country"]) = "Ghana"
print(my_dict["name"])  # Output: Shams
print(my_dict(["age"]))  # Output: 29
print(my_dict(["city"]))  # Output: Accra
print(my_dict(["country"]))  # Output: KeyError: 'country'
"""
Records/Structs/Tuples and Objects
Demonstrates different ways to group related data
"""
from dataclasses import dataclass
from typing import NamedTuple
from collections import namedtuple

# 1. Using a simple class (Object-Oriented approach)
class PersonClass:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city
    
    def __str__(self):
        return f"Person({self.name}, {self.age}, {self.city})"

# 2. Using dataclass (modern Python approach)
@dataclass
class PersonDataclass:
    name: str
    age: int
    city: str

# 3. Using NamedTuple (typed tuple)
class PersonNamedTuple(NamedTuple):
    name: str
    age: int
    city: str

# 4. Using namedtuple (classic approach)
PersonTuple = namedtuple('Person', ['name', 'age', 'city'])

# 5. Using regular tuple
def demonstrate_tuple():
    person_tuple = ("Alice", 30, "Tokyo")
    name, age, city = person_tuple  # tuple unpacking
    return person_tuple, name, age, city

# 6. Using dictionary (record-like structure)
def demonstrate_dict():
    person_dict = {
        "name": "Alice",
        "age": 30,
        "city": "Tokyo"
    }
    return person_dict

if __name__ == "__main__":
    print("=== Different ways to represent structured data ===")
    
    # Class instance
    person1 = PersonClass("Alice", 30, "Tokyo")
    print(f"Class: {person1}")
    
    # Dataclass
    person2 = PersonDataclass("Bob", 25, "Osaka")
    print(f"Dataclass: {person2}")
    
    # NamedTuple
    person3 = PersonNamedTuple("Charlie", 35, "Kyoto")
    print(f"NamedTuple: {person3}")
    
    # namedtuple
    person4 = PersonTuple("David", 28, "Yokohama")
    print(f"namedtuple: {person4}")
    
    # Regular tuple
    tuple_data, name, age, city = demonstrate_tuple()
    print(f"Tuple: {tuple_data} -> {name}, {age}, {city}")
    
    # Dictionary
    dict_data = demonstrate_dict()
    print(f"Dictionary: {dict_data}")
    
    print("\n=== Accessing data ===")
    print(f"Class access: {person1.name}")
    print(f"Dataclass access: {person2.name}")
    print(f"NamedTuple access: {person3.name}")
    print(f"namedtuple access: {person4.name}")
    print(f"Dict access: {dict_data['name']}")

# Type hints in Python
# Type hints tell readers (and editors) what type of value a function expects and returns.
# Python does NOT enforce them at runtime. A wrong type still runs unless a checker catches it.
# Tools such as mypy or the type checker in VS Code/PyCharm read the hints and warn you.
#
# Syntax:
#   variable: type = value
#   def function(param: type) -> return_type:
#
# This file uses Python 3.9 syntax: list[int] and dict[str, int] work directly.
# Optional[...] is used for values that may be None (it works on every version).

from typing import Optional

# -------------------------------------------------------------------
# 1. Hints on variables
# -------------------------------------------------------------------
age: int = 25
price: float = 19.99
name: str = "Asha"
is_student: bool = True

print(name, age, price, is_student)

# -------------------------------------------------------------------
# 2. Hints on function parameters and return values
# -------------------------------------------------------------------
# "-> int" says the function returns an integer.
def add(a: int, b: int) -> int:
    return a + b

print("Sum:", add(2, 3))

# -------------------------------------------------------------------
# 3. A function that returns nothing: -> None
# -------------------------------------------------------------------
def greet(name: str) -> None:
    print(f"Hello, {name}!")

greet("Ravi")

# -------------------------------------------------------------------
# 4. Collections: list, dict, tuple, set
# -------------------------------------------------------------------
# The type inside the brackets says what the items hold.
fruits: list[str] = ["apple", "banana"]
scores: dict[str, int] = {"asha": 82, "ravi": 67}
point: tuple[int, int] = (10, 20)          # a tuple with exactly two integers
unique_ids: set[int] = {1, 2, 3}

def average(values: list[float]) -> float:
    return sum(values) / len(values)

print("Average:", average([80.0, 90.0]))

# -------------------------------------------------------------------
# 5. Optional: a value that may be None
# -------------------------------------------------------------------
# Optional[int] means "an int, or None". It is safer than a plain int when None is possible.
def find_score(scores_dict: dict[str, int], student: str) -> Optional[int]:
    return scores_dict.get(student)        # returns None if the student is not there

print("Score for asha:", find_score(scores, "asha"))
print("Score for meera:", find_score(scores, "meera"))

# -------------------------------------------------------------------
# 6. Default values together with hints
# -------------------------------------------------------------------
def greet_user(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

print(greet_user("Asha"))
print(greet_user("Asha", greeting="Welcome"))

# -------------------------------------------------------------------
# 7. Hints for *args and **kwargs
# -------------------------------------------------------------------
# *args: int means every extra value must be an int. The inside is a tuple of ints.
# **kwargs: str means every value in kwargs must be a str.
def total(*numbers: int) -> int:
    return sum(numbers)

def show_info(**details: str) -> None:
    for key, value in details.items():
        print(f"{key}: {value}")

print("Total:", total(1, 2, 3))
show_info(city="Pune", course="Python")

# -------------------------------------------------------------------
# 8. Type aliases: give a complex type a short name
# -------------------------------------------------------------------
# Student = tuple[str, int] means a Student is a (name, marks) pair.
Student = tuple[str, int]

def best_student(students: list[Student]) -> Student:
    return max(students, key=lambda s: s[1])     # max by marks

roster: list[Student] = [("Asha", 82), ("Ravi", 67), ("Meera", 91)]
print("Best student:", best_student(roster))

# -------------------------------------------------------------------
# 9. Hints do not stop wrong values at runtime
# -------------------------------------------------------------------
# This line breaks the hint, but Python still runs it without an error.
# A type checker such as mypy would report it before the program runs.
print("Hints are not enforced:", add("2", "3"))     # prints 23, which is wrong for int hints

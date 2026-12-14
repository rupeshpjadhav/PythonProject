# Packing and Unpacking in Python
# Packing means putting several values into one container, such as a tuple.
# Unpacking means taking the values out of a container and assigning them to separate variables.
# Python does this in many places: assignments, loops, function calls, and function definitions.

# -------------------------------------------------------------------
# 1. Tuple packing: several values become one tuple
# -------------------------------------------------------------------
# Writing values separated by commas creates a tuple, even without brackets.
point = 10, 20, 30
print("Packed tuple:", point, type(point))

# Brackets are optional, but they make the tuple easier to read.
person = ("VJ", 41, "Pune")
print("Packed with brackets:", person)

# -------------------------------------------------------------------
# 2. Basic unpacking: the number of variables must match the number of values
# -------------------------------------------------------------------
x, y, z = point
print("Unpacked:", x, y, z)

name, age, city = person
print(f"{name} is {age} years old and lives in {city}")

# If the counts differ, Python raises ValueError.
# a, b = point   # ValueError: too many values to unpack (expected 2)

# -------------------------------------------------------------------
# 3. Unpacking works on any iterable, not just tuples
# -------------------------------------------------------------------
# Lists, strings, and sets can be unpacked too, as long as the count matches.
first, second, third = ["red", "green", "blue"]
print("From a list:", first, second, third)

a, b = "hi"                       # each character goes into its own variable
print("From a string:", a, b)

# -------------------------------------------------------------------
# 4. Swapping two values without a temporary variable
# -------------------------------------------------------------------
# The right side is packed into a tuple first, then unpacked into the left side.
m, n = 5, 9
m, n = n, m
print("After swap:", m, n)

# -------------------------------------------------------------------
# 5. Star unpacking: one variable collects the leftover values as a list
# -------------------------------------------------------------------
# The starred variable always becomes a list, even if it holds only one value or none.
scores = [90, 85, 70, 65, 88]

best, *others = scores           # best gets the first value, others gets the rest
print("Best:", best, "| Others:", others)

*earlier, last = scores          # earlier gets everything except the last value
print("Earlier:", earlier, "| Last:", last)

first_score, *middle, final_score = scores   # first and last are fixed, middle takes the rest
print("First:", first_score, "| Middle:", middle, "| Final:", final_score)

# Only one starred variable is allowed in one assignment.
# *a, *b = scores   # SyntaxError

# -------------------------------------------------------------------
# 6. Ignoring values with _
# -------------------------------------------------------------------
# _ is a common name for a value you do not need. It still must be unpacked into a name.
year, _, day = (2026, "ignored", 10)
print("Year and day only:", year, day)

# -------------------------------------------------------------------
# 7. Nested unpacking: a tuple inside a tuple
# -------------------------------------------------------------------
# Parentheses show the structure of the nested data.
location = ("Pune", (18.52, 73.85))
city_name, (latitude, longitude) = location
print(f"{city_name}: lat {latitude}, lon {longitude}")

# -------------------------------------------------------------------
# 8. Unpacking in a for loop
# -------------------------------------------------------------------
# A list of tuples unpacks cleanly inside the loop header.
students = [("Asha", 88), ("Ravi", 75), ("Meera", 91)]
for student_name, marks in students:
    print(f"{student_name} scored {marks}")

# enumerate() and dict.items() return pairs, so they use the same pattern.
for index, fruit in enumerate(["apple", "banana"], start=1):
    print(index, fruit)

prices = {"tea": 20, "coffee": 35}
for item, price in prices.items():
    print(f"{item} costs {price}")

# -------------------------------------------------------------------
# 9. Unpacking into a function call with *
# -------------------------------------------------------------------
# * spreads a list or tuple into separate positional arguments.
def add_three(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
print("Sum with *:", add_three(*numbers))       # same as add_three(1, 2, 3)

# -------------------------------------------------------------------
# 10. Unpacking into a function call with **
# -------------------------------------------------------------------
# ** spreads a dictionary into keyword arguments. The keys must match the parameter names.
def describe(name, age):
    return f"{name} is {age}"

person_info = {"name": "Ravi", "age": 23}
print(describe(**person_info))                  # same as describe(name="Ravi", age=23)

# -------------------------------------------------------------------
# 11. Packing inside a function: *args and **kwargs
# -------------------------------------------------------------------
# In a function definition, * and ** do the reverse: they pack extra arguments.
def show(*args, **kwargs):
    print("args (tuple):", args)           # extra positional values are packed into a tuple
    print("kwargs (dict):", kwargs)        # extra keyword values are packed into a dictionary

show(1, 2, color="red", size="M")

# Combining both: unpack a list into a call, and the function packs it again.
show(*numbers, **{"mode": "fast"})

# -------------------------------------------------------------------
# 12. Merging with unpacking
# -------------------------------------------------------------------
# Lists can be joined by unpacking them into a new list.
morning = ["tea", "toast"]
evening = ["soup", "rice"]
menu = [*morning, "lunch", *evening]
print("Menu:", menu)

# Dictionaries can be merged the same way. Later keys overwrite earlier ones.
defaults = {"theme": "light", "font": 12}
settings = {**defaults, "font": 14}
print("Settings:", settings)

# -------------------------------------------------------------------
# 13. Returning several values and unpacking them
# -------------------------------------------------------------------
# A function that returns a, b is really packing them into a tuple.
def min_and_max(values):
    return min(values), max(values)

lowest, highest = min_and_max([7, 2, 9, 4])
print("Lowest:", lowest, "| Highest:", highest)

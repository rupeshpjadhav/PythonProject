# Python Basics Cheat Sheet
# This file brings together the most important Python concepts for quick revision.
# It is designed for beginners to learn the basics in one place.
# For deeper examples, see the topic files in this folder:
#   StringExamples.py, ListExamples.py, TupplesExamples.py, SetExamples.py, DictExamples.py,
#   ConditionalStatementsExamples.py, LoopExamples.py, functionExamples.py

# =====================================================
# 1. PYTHON DATA TYPES
# =====================================================
# int: whole numbers
age = 25
print("int example:", age)

# float: decimal numbers
price = 19.99
print("float example:", price)

# str: text
name = "Rupesh"
print("str example:", name)

# bool: True or False
is_student = True
print("bool example:", is_student)

# list: ordered and mutable
fruits = ["apple", "banana", "mango"]
print("list example:", fruits)

# tuple: ordered and immutable
point = (10, 20)
print("tuple example:", point)

# set: unique values, unordered
numbers = {1, 2, 3, 3, 4}
print("set example:", numbers)

# dict: key-value pairs
student = {"name": "Alice", "age": 21}
print("dict example:", student)

# None: no value
result = None
print("None example:", result)

# type() tells you the type of any value
print("type of 19.99:", type(19.99))
print("type of 'hi':", type("hi"))

# =====================================================
# 2. VARIABLES AND ASSIGNMENT
# =====================================================
# Variable names should be descriptive and follow Python naming rules.
value1 = 10
value2 = 20
sum_value = value1 + value2
print("sum:", sum_value)

# Several variables can be assigned in one line.
x, y, z = 1, 2, 3
print("x, y, z:", x, y, z)

# Swapping two variables without a temporary variable
x, y = y, x
print("after swap:", x, y)

# Augmented assignment: shorter way to update a value
score = 10
score += 5      # same as score = score + 5
score *= 2      # same as score = score * 2
print("score:", score)

# =====================================================
# 3. OPERATORS
# =====================================================
print("Arithmetic:", 10 + 5, 10 - 5, 10 * 5, 10 / 5)
print("Modulo:", 10 % 3)
print("Exponent:", 2 ** 3)
print("Floor division:", 10 // 3)     # 3 (whole number, rounded down)
print("Comparison:", 5 > 3, 5 == 5)
print("Logical:", True and False, True or False, not True)
print("Membership:", "a" in "apple", 4 not in [1, 2, 3])

# =====================================================
# 4. STRING METHODS
# =====================================================
text = " python is fun "
print("upper():", text.upper())
print("lower():", text.lower())
print("strip():", text.strip())
print("split():", text.strip().split())
print("replace():", text.strip().replace("fun", "easy"))
print("find():", text.find("fun"))
print("len():", len(text))
print("slice:", text[0:6])

# Strings are immutable, so methods return a new string instead of changing the original.
original = "hello"
shouted = original.upper()
print("original still:", original, "| new:", shouted)

# Indexing and slicing
word = "Python"
print("first letter:", word[0])           # P
print("last letter:", word[-1])           # n
print("first three:", word[:3])           # Pyt
print("reversed:", word[::-1])            # nohtyP

# f-strings: the easiest way to build text with variables
language = "Python"
version = 3.12
print(f"I am learning {language} {version}")
print(f"Price with tax: {19.99 * 1.18:.2f}")   # :.2f means 2 decimal places

# Checking content
print("starts with 'Py':", word.startswith("Py"))
print("is digit '123':", "123".isdigit())
print("split by comma:", "red,green,blue".split(","))
print("join with dash:", "-".join(["2026", "12", "08"]))

# =====================================================
# 5. LIST METHODS
# =====================================================
items = [3, 1, 4, 2]
items.append(5)
print("after append:", items)
items.insert(1, 10)
print("after insert:", items)
items.remove(10)
print("after remove:", items)
print("pop:", items.pop())
print("sorted:", sorted(items))
print("index:", items.index(4))
print("count:", items.count(4))

# Indexing and slicing work just like strings
colors = ["red", "green", "blue", "yellow"]
print("first color:", colors[0])
print("last color:", colors[-1])
print("middle two:", colors[1:3])        # ['green', 'blue']

# Changing an item by position
colors[0] = "pink"
print("after change:", colors)

# Adding several items at once
colors.extend(["black", "white"])
print("after extend:", colors)

# List comprehension: build a new list in one line
doubled = [n * 2 for n in [1, 2, 3, 4]]
print("doubled:", doubled)

# Sorting in place and reversing
scores = [70, 95, 60]
scores.sort(reverse=True)
print("high to low:", scores)

# =====================================================
# 6. TUPLE, SET, DICTIONARY
# =====================================================
# Tuple
coords = (10, 20)
print("tuple coords:", coords)
x_pos, y_pos = coords               # unpacking
print("unpacked:", x_pos, y_pos)

# Packing and unpacking in brief (full examples in ../02_Advanced/PackingUnpackingExamples.py)
packed = 1, 2, 3                    # packing: values grouped into a tuple
first, *rest = packed               # star unpacking: rest becomes a list [2, 3]
print("star unpacking:", first, rest)
p, q = 7, 8                         # p and q unpacked from the packed tuple (7, 8)
p, q = q, p                         # swap two values without a temporary variable
print("swapped:", p, q)
print("tuple count of 10:", (10, 20, 10).count(10))

# A one-item tuple needs a trailing comma
single = (5,)
print("single item tuple:", single, type(single))

# Set
letters = {"a", "b", "a", "c"}
print("set letters:", letters)

# Set operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print("union (all):", set_a | set_b)
print("intersection (common):", set_a & set_b)
print("difference (only in a):", set_a - set_b)

# Adding and removing from a set
letters.add("d")
letters.discard("z")                # discard does not raise an error if the item is missing
print("after add and discard:", letters)

# Dictionary
person = {"name": "John", "age": 30}
print("person name:", person["name"])
person["city"] = "Mumbai"
print("updated person:", person)

# get() returns a default instead of raising KeyError when the key is missing
print("phone:", person.get("phone", "not provided"))

# Looping over keys and values together
for key, value in person.items():
    print(f"  {key} = {value}")

# Dictionaries can hold lists and other dictionaries
school = {
    "name": "Greenwood",
    "students": ["Asha", "Ravi"],
    "principal": {"name": "Dr. Shah", "years": 12},
}
print("first student:", school["students"][0])
print("principal name:", school["principal"]["name"])

# =====================================================
# 7. CONDITIONAL STATEMENTS
# =====================================================
marks = 75
if marks >= 80:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")

# Combining conditions
is_member = True
purchase_total = 120
if is_member and purchase_total > 100:
    print("You get a 10% discount.")
elif is_member or purchase_total > 500:
    print("You get a 5% discount.")
else:
    print("No discount.")

# Shorter one-line choice (conditional expression)
status = "pass" if marks >= 40 else "fail"
print("status:", status)

# =====================================================
# 8. LOOPS
# =====================================================
print("For loop:")
for i in range(1, 5):
    print(i)

print("While loop:")
count = 0
while count < 3:
    print(count)
    count += 1

# break stops a loop early, continue skips to the next round
print("Break and continue:")
for n in range(1, 8):
    if n == 2:
        continue          # skip 2
    if n == 5:
        break             # stop completely at 5
    print(n)

# Looping with the position number
for index, fruit in enumerate(fruits):
    print(index, fruit)

# Looping over two lists together
for name_item, score_item in zip(["Asha", "Ravi"], [88, 79]):
    print(name_item, "scored", score_item)

# =====================================================
# 9. FUNCTIONS
# =====================================================

def add(a, b):
    return a + b

print("Function result:", add(5, 7))

# Default values for parameters
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Asha"))
print(greet("Asha", greeting="Welcome"))

# A function can return more than one value
def min_max(values):
    return min(values), max(values)

low, high = min_max([4, 9, 1])
print("low:", low, "high:", high)

# *args collects any number of positional arguments
def total(*nums):
    return sum(nums)

print("total of 1..4:", total(1, 2, 3, 4))

# **kwargs collects any number of keyword arguments
def show_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

show_info(city="Pune", course="Python")

# Lambda: a small unnamed function
square = lambda n: n * n
print("square of 9:", square(9))

# =====================================================
# 10. BUILT-IN FUNCTIONS
# =====================================================
print("len([1,2,3]):", len([1, 2, 3]))
print("sum([1,2,3]):", sum([1, 2, 3]))
print("min([3,1,7]):", min([3, 1, 7]))
print("max([3,1,7]):", max([3, 1, 7]))
print("abs(-9):", abs(-9))
print("round(3.14159, 2):", round(3.14159, 2))
print("type(10):", type(10))
print("str(100):", str(100))
print("int('100'):", int('100'))
print("float('2.5'):", float('2.5'))
print("list('abc'):", list('abc'))
print("set([1,2,2]):", set([1, 2, 2]))
print("sorted([3,1,2]):", sorted([3, 1, 2]))
print("reversed list:", list(reversed([1, 2, 3])))
print("any([0, 0, 5]):", any([0, 0, 5]))
print("all([1, 2, 3]):", all([1, 2, 3]))
print("input() reads text from the user (not used here so the file runs without waiting)")

# =====================================================
# 11. FILE HANDLING
# =====================================================
with open("demo_file.txt", "w") as file:
    file.write("Hello Python\n")
    file.write("This is a demo file.\n")

with open("demo_file.txt", "r") as file:
    content = file.read()
    print("File content:", content)

# Reading line by line
with open("demo_file.txt", "r") as file:
    for line in file:
        print("Line:", line.strip())

# =====================================================
# 12. IMPORTANT NOTES
# =====================================================
# - Lists are mutable, tuples are immutable.
# - Strings are immutable, so methods return new strings.
# - Dictionaries store data as key-value pairs.
# - Sets remove duplicates automatically.
# - Functions help reuse code.
# - Built-in functions save time and make code simpler.
# - Indentation defines blocks in if statements, loops, and functions.
# - range(a, b) stops before b, so range(1, 5) gives 1, 2, 3, 4.

# End of cheat sheet.

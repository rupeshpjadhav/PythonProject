# Comprehensions in Python
# A comprehension builds a list, dictionary, or set in one line, using a loop inside brackets.
# Pattern for a list:       [expression for item in iterable if condition]
# Pattern for a dictionary: {key_expr: value_expr for item in iterable if condition}
# The result is the same as a for loop that appends or assigns, just shorter.

# -------------------------------------------------------------------
# 1. List comprehension: the basic form
# -------------------------------------------------------------------
numbers = [1, 2, 3, 4, 5]

# Long way: a loop that appends each square.
squares_loop = []
for n in numbers:
    squares_loop.append(n * n)

# Short way: the same result in one line.
# Read it as: "n * n, for each n in numbers".
squares = [n * n for n in numbers]
print("Squares:", squares)
print("Same result:", squares == squares_loop)

# -------------------------------------------------------------------
# 2. List comprehension with a filter
# -------------------------------------------------------------------
# The "if" at the end keeps only the items that match the condition.
evens = [n for n in range(1, 11) if n % 2 == 0]
print("Even numbers:", evens)

# -------------------------------------------------------------------
# 3. List comprehension with if/else
# -------------------------------------------------------------------
# When you want a value for every item, put the if/else before the "for".
# Here every number becomes a label, instead of being removed.
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
print("Labels:", labels)

# -------------------------------------------------------------------
# 4. Transforming strings
# -------------------------------------------------------------------
words = ["python", "list", "comprehension"]
capitalized = [word.capitalize() for word in words]
print("Capitalized:", capitalized)

# Lengths of each word
lengths = [len(word) for word in words]
print("Lengths:", lengths)

# -------------------------------------------------------------------
# 5. Nested loops in a comprehension
# -------------------------------------------------------------------
# Two "for" parts act like two nested loops. The first "for" is the outer loop.
pairs = [(x, y) for x in [1, 2] for y in ["a", "b"]]
print("Pairs:", pairs)

# Flattening a list of lists into one list
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [value for row in matrix for value in row]
print("Flattened:", flat)

# -------------------------------------------------------------------
# 6. Dictionary comprehension
# -------------------------------------------------------------------
# Same idea, but each item produces a key and a value, separated by a colon.
squares_dict = {n: n * n for n in range(1, 6)}
print("Squares dictionary:", squares_dict)

# Filter while building: keep only the passing marks.
marks = {"asha": 82, "ravi": 45, "meera": 91}
passed = {name: score for name, score in marks.items() if score >= 50}
print("Passed:", passed)

# Swap keys and values. Works only if the values are unique (keys must be unique).
capital_to_country = {"France": "Paris", "Japan": "Tokyo"}
country_to_capital = {capital: country for country, capital in capital_to_country.items()}
print("Reversed:", country_to_capital)

# -------------------------------------------------------------------
# 7. Dictionary comprehension from two lists
# -------------------------------------------------------------------
# zip() pairs the items from both lists, then the comprehension turns each pair into a key and value.
names = ["asha", "ravi"]
ages = [21, 23]
people = {name: age for name, age in zip(names, ages)}
print("People:", people)

# -------------------------------------------------------------------
# 8. Set comprehension
# -------------------------------------------------------------------
# Braces with a single expression (no colon) create a set, which removes duplicates.
word_lengths = {len(word) for word in ["one", "two", "three", "four"]}
print("Unique lengths:", word_lengths)

# -------------------------------------------------------------------
# 9. When not to use a comprehension
# -------------------------------------------------------------------
# If the logic needs several steps or is hard to read, a normal for loop is clearer.
# A comprehension should fit on one line, or two at most.

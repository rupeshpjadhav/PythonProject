# Function examples in Python
# A function is a reusable block of code that performs a specific task.
# Functions help us organize code and avoid repetition.
# You define a function with the "def" keyword, then call it by writing its name followed by parentheses.

# -------------------------------------------------------------------
# 1. Basic functions: parameters and return values
# -------------------------------------------------------------------
# This function adds two numbers and returns the result.
# a and b are parameters: placeholders that receive values when the function is called.
def add_nums(a, b):
    return a + b

# 10 and 20 are arguments: the actual values passed in.
result = add_nums(10, 20)
print("The sum is:", result)

# This function subtracts the second value from the first one.
def sub_nums(a, b):
    return a - b

difference = sub_nums(30, 10)
print("The difference is:", difference)

# A function without return gives back None.
# It is useful when the function only prints or changes something.
def say_hello(name):
    print(f"Hello, {name}!")

value = say_hello("Asha")
print("Return value of say_hello:", value)    # None

# -------------------------------------------------------------------
# 2. Default parameter values
# -------------------------------------------------------------------
# If the caller does not pass a value, the default is used.
# Parameters with defaults must come after parameters without defaults.
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ravi"))                  # uses the default greeting
print(greet("Ravi", "Good morning"))  # overrides the default

# -------------------------------------------------------------------
# 3. Keyword arguments
# -------------------------------------------------------------------
# You can name the arguments when calling. The order then does not matter.
def describe_pet(animal, name, age):
    return f"{name} is a {age}-year-old {animal}."

print(describe_pet(animal="dog", age=3, name="Bruno"))

# -------------------------------------------------------------------
# 4. Returning multiple values
# -------------------------------------------------------------------
# Python packs several return values into a tuple, so you can unpack them into separate variables.
def min_and_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = min_and_max([7, 2, 9, 4])
print("Lowest:", lowest, "| Highest:", highest)

# -------------------------------------------------------------------
# 5. Variable-length arguments: *args and **kwargs
# -------------------------------------------------------------------
# *args collects any number of positional arguments into a tuple.
def total(*numbers):
    print("Received:", numbers)
    return sum(numbers)

print("Total:", total(1, 2, 3, 4))

# **kwargs collects any number of keyword arguments into a dictionary.
def show_profile(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

show_profile(name="Meera", city="Pune", role="student")

# -------------------------------------------------------------------
# 6. Scope: local vs global variables
# -------------------------------------------------------------------
# Variables created inside a function are local and disappear when the function ends.
# Variables created outside are global and can be read inside a function.
message = "global message"

def show_message():
    local_message = "local message"    # only exists inside this function
    print(message)                     # reading a global is allowed
    print(local_message)

show_message()
# print(local_message)  # would raise NameError here, because local_message is not visible outside

# The "global" keyword lets a function change a global variable. Use it sparingly.
counter = 0

def increase_counter():
    global counter
    counter += 1

increase_counter()
increase_counter()
print("Counter after two calls:", counter)    # 2

# -------------------------------------------------------------------
# 7. Docstrings: describing what a function does
# -------------------------------------------------------------------
# A string placed right under the def line is the docstring.
# help(function_name) and editors show it to explain the function.
def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit and return the result."""
    return celsius * 9 / 5 + 32

print("25 C in F:", celsius_to_fahrenheit(25))
print("Docstring:", celsius_to_fahrenheit.__doc__)

# -------------------------------------------------------------------
# 8. Lambda functions: small one-line functions
# -------------------------------------------------------------------
# A lambda has no name and can only hold a single expression.
# It is handy when you need a quick function for something like sorting.
square = lambda x: x * x
print("Square of 6:", square(6))

students = [("Asha", 82), ("Ravi", 67), ("Meera", 91)]
# sorted() uses the lambda as a key, so the list is ordered by the second item (the marks).
by_marks = sorted(students, key=lambda student: student[1])
print("Sorted by marks:", by_marks)

# -------------------------------------------------------------------
# 9. Recursion: a function that calls itself
# -------------------------------------------------------------------
# Every recursive function needs a base case, which stops the calls.
# Without a base case, the function would call itself forever.
def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)

print("Factorial of 5:", factorial(5))    # 5 * 4 * 3 * 2 * 1 = 120

# -------------------------------------------------------------------
# 10. Functions as values
# -------------------------------------------------------------------
# Functions are objects, so you can store them in variables or pass them to other functions.
def apply_twice(func, value):
    return func(func(value))

def add_three(x):
    return x + 3

print("Applying add_three twice to 10:", apply_twice(add_three, 10))   # 16

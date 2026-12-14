# Lambda functions in Python
# A lambda is a small, unnamed function written in one expression.
# Syntax: lambda parameters: expression
# The value of the expression is returned automatically, so there is no "return" keyword.
# Use lambda for short, one-off logic. Use "def" for anything longer or reused in many places.

# -------------------------------------------------------------------
# 1. A normal function compared with a lambda
# -------------------------------------------------------------------
def square(x):
    return x * x

# The lambda does the same job as the function above, written in one line.
square_lambda = lambda x: x * x

print("Function:", square(4))
print("Lambda:", square_lambda(4))

# A lambda can be called right away without being given a name.
print("Called directly:", (lambda a, b: a + b)(3, 4))

# -------------------------------------------------------------------
# 2. Lambda with several parameters
# -------------------------------------------------------------------
add = lambda a, b: a + b
print("Add:", add(10, 5))

# -------------------------------------------------------------------
# 3. Lambda with a conditional expression
# -------------------------------------------------------------------
# The conditional expression is the only "statement" allowed inside a lambda.
is_adult = lambda age: "adult" if age >= 18 else "minor"
print("Age 20 is an", is_adult(20))

# -------------------------------------------------------------------
# 4. Lambda as a key for sorting
# -------------------------------------------------------------------
# sorted() and max() accept a key function that says what to compare by.
students = [("Asha", 82), ("Ravi", 67), ("Meera", 91)]

by_marks = sorted(students, key=lambda student: student[1])     # sort by the second item (marks)
print("Lowest to highest:", by_marks)

by_name = sorted(students, key=lambda student: student[0])      # sort by the first item (name)
print("By name:", by_name)

best = max(students, key=lambda student: student[1])
print("Top student:", best)

# -------------------------------------------------------------------
# 5. Lambda with filter() and map()
# -------------------------------------------------------------------
# map(function, data) applies the function to every item.
# filter(function, data) keeps the items where the function returns True.
# Both return iterators, so wrap them in list() to see the results.
numbers = [1, 2, 3, 4, 5, 6]

doubled = list(map(lambda n: n * 2, numbers))
print("Doubled:", doubled)

evens = list(filter(lambda n: n % 2 == 0, numbers))
print("Evens:", evens)

# -------------------------------------------------------------------
# 6. Lambda that replaces a simple one-line function
# -------------------------------------------------------------------
# Instead of writing a def just to pass it somewhere, a lambda is often shorter and clear enough.
prices = {"tea": 20, "coffee": 35, "juice": 15}

# Same idea written with def, which is longer for this small job:
def get_price(item):
    return prices[item]

cheapest = min(prices, key=lambda item: prices[item])
print("Cheapest:", cheapest, "costs", prices[cheapest])

# -------------------------------------------------------------------
# 7. When to avoid lambda
# -------------------------------------------------------------------
# Lambdas cannot contain statements such as print() in a clear way, and they have no docstring.
# If the function is used in many places, or needs a name for debugging, use def instead.

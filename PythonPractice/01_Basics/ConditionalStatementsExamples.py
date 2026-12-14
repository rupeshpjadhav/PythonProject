# Conditional Statements in Python
# Conditional statements let a program choose what to do based on whether a condition is True or False.
# Python uses indentation (usually 4 spaces) to show which lines belong to each block.
# The keywords are: if, elif (short for "else if"), and else.

# -------------------------------------------------------------------
# 1. Simple if statement
# -------------------------------------------------------------------
# The indented code runs only when the condition is True.
temperature = 35
if temperature > 30:
    print("It is hot outside.")

# -------------------------------------------------------------------
# 2. if / else
# -------------------------------------------------------------------
# else handles every case where the if condition is False.
age = 16
if age >= 18:
    print("You can vote.")
else:
    print("You are too young to vote.")

# -------------------------------------------------------------------
# 3. if / elif / else chain
# -------------------------------------------------------------------
# Python checks the conditions from top to bottom and runs the first block that is True.
# Once one block runs, the rest are skipped.
marks = 75
if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
else:
    print("Grade: C")

# Order matters: 75 would match the ">= 60" check if the ">= 75" check were placed later.

# -------------------------------------------------------------------
# 4. Comparison operators
# -------------------------------------------------------------------
# == equal to           != not equal to
# >  greater than       <  less than
# >= greater or equal   <= less or equal
x, y = 5, 10
print(x == y)    # False
print(x != y)    # True
print(x < y)     # True

# Be careful: = assigns a value, == compares two values.
# if x = 5:  would raise a SyntaxError.

# -------------------------------------------------------------------
# 5. Logical operators: and, or, not
# -------------------------------------------------------------------
# and: both conditions must be True
# or:  at least one condition must be True
# not: flips True to False and False to True
is_student = True
has_id = False

if is_student and has_id:
    print("Student discount applies.")
elif is_student or has_id:
    print("Partial discount may apply.")
else:
    print("No discount.")

is_raining = False
if not is_raining:
    print("No umbrella needed.")

# -------------------------------------------------------------------
# 6. Chained comparisons
# -------------------------------------------------------------------
# Python allows a range check written the way you would read it in maths.
score = 72
if 60 <= score < 80:
    print("Score is in the middle range.")

# -------------------------------------------------------------------
# 7. Truthy and falsy values
# -------------------------------------------------------------------
# An if statement does not need a bool. Empty or zero values count as False.
# Falsy: False, None, 0, 0.0, "", [], (), {}, set()
# Everything else is truthy.
name = ""
if name:
    print("Hello,", name)
else:
    print("Name is empty.")

cart = []
if not cart:
    print("Your cart is empty.")

# -------------------------------------------------------------------
# 8. Membership and identity checks
# -------------------------------------------------------------------
# "in" checks whether a value is inside a collection.
allowed_colors = ["red", "green", "blue"]
choice = "green"
if choice in allowed_colors:
    print(f"{choice} is allowed.")

# "is" checks whether two names point to the same object.
# Use "is" with None, and use == for comparing values.
result = None
if result is None:
    print("No result yet.")

# -------------------------------------------------------------------
# 9. Nested conditions
# -------------------------------------------------------------------
# An if can live inside another if. Each level needs its own indentation.
has_ticket = True
age_for_movie = 20
if has_ticket:
    if age_for_movie >= 18:
        print("Enjoy the movie!")
    else:
        print("This movie is for adults only.")
else:
    print("Please buy a ticket first.")

# -------------------------------------------------------------------
# 10. Conditional (ternary) expression
# -------------------------------------------------------------------
# A short one-line form of if/else. Use it for simple choices only.
# Format: value_if_true if condition else value_if_false
number = 7
parity = "even" if number % 2 == 0 else "odd"
print(f"{number} is {parity}")

# -------------------------------------------------------------------
# 11. Choosing one value from several exact matches
# -------------------------------------------------------------------
# An if/elif chain works in every Python version.
# In Python 3.10 and newer, the "match" statement does the same job with cleaner syntax:
#   match day:
#       case 1:
#           print("Monday")
#       case _:          # "_" is the default case, like else
#           print("Another day")
day = 3
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
else:
    print("Another day")

# -------------------------------------------------------------------
# 12. Checking many conditions together
# -------------------------------------------------------------------
# A small program: check whether a password is acceptable.
password = "Secret123"
long_enough = len(password) >= 8
has_digit = any(char.isdigit() for char in password)   # any() returns True if at least one item is True
has_upper = any(char.isupper() for char in password)

if long_enough and has_digit and has_upper:
    print("Password is strong enough.")
else:
    print("Password needs at least 8 characters, a digit, and an uppercase letter.")

# Loops in Python
# A loop repeats a block of code.
# for loops are used when you know what you are looping over (a range, a list, a string, etc.).
# while loops are used when you repeat until a condition becomes False.

# -------------------------------------------------------------------
# 1. for loop with range()
# -------------------------------------------------------------------
# range(stop) gives 0, 1, ..., stop-1. The stop value is never included.
for i in range(3):
    print("Count:", i)           # prints 0, 1, 2

# range(start, stop) starts at start and stops before stop.
for i in range(1, 6):
    print("Number:", i)         # prints 1 to 5

# range(start, stop, step) jumps by step each time.
for i in range(0, 11, 2):
    print("Even:", i)           # prints 0, 2, 4, 6, 8, 10

# Counting backward
for i in range(5, 0, -1):
    print("Countdown:", i)      # prints 5, 4, 3, 2, 1

# -------------------------------------------------------------------
# 2. for loop over a list, tuple, set, string, and dictionary
# -------------------------------------------------------------------
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print("Fruit:", fruit)

# A string is a sequence of characters, so you can loop over each letter.
for letter in "Python":
    print(letter)

# Looping over a dictionary goes through its keys by default.
student = {"name": "Asha", "age": 21}
for key in student:
    print(key, "->", student[key])

# .items() gives both key and value together.
for key, value in student.items():
    print(f"{key}: {value}")

# -------------------------------------------------------------------
# 3. enumerate(): index and value together
# -------------------------------------------------------------------
# enumerate() saves you from keeping a separate counter variable.
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# start= changes the first index number (the default is 0).
for number, fruit in enumerate(fruits, start=1):
    print(f"{number}. {fruit}")

# -------------------------------------------------------------------
# 4. zip(): loop over two lists together
# -------------------------------------------------------------------
names = ["Asha", "Ravi", "Meera"]
scores = [82, 67, 91]
for name, score in zip(names, scores):
    print(f"{name} scored {score}")

# zip() stops at the shortest list, so extra items in the longer list are ignored.

# -------------------------------------------------------------------
# 5. break and continue
# -------------------------------------------------------------------
# break ends the loop immediately.
for number in range(1, 10):
    if number == 4:
        print("Found 4, stopping the loop.")
        break
    print("Checking", number)

# continue skips the rest of this round and moves to the next item.
for number in range(1, 7):
    if number % 2 == 0:
        continue                 # skip even numbers
    print("Odd number:", number)

# -------------------------------------------------------------------
# 6. else clause on a loop
# -------------------------------------------------------------------
# The else block runs only when the loop finishes normally (without break).
# This is useful for "search and stop early" checks.
target = 7
for number in [2, 4, 6, 8]:
    if number == target:
        print("Target found.")
        break
else:
    print(f"{target} is not in the list.")

# -------------------------------------------------------------------
# 7. while loop
# -------------------------------------------------------------------
# The loop keeps running while the condition is True.
# Make sure something inside the loop eventually makes the condition False, or the loop never ends.
countdown = 3
while countdown > 0:
    print("Launch in", countdown)
    countdown -= 1              # same as countdown = countdown - 1
print("Liftoff!")

# A common pattern: keep asking until the input is valid.
# Here the answers are a fixed list so the example runs without waiting for typing.
answers = ["abc", "", "42"]
attempt = 0
number_text = answers[attempt]
while not number_text.isdigit():
    print("Not a number, try again.")
    attempt += 1
    number_text = answers[attempt]
print("Valid number:", int(number_text))

# -------------------------------------------------------------------
# 8. Nested loops
# -------------------------------------------------------------------
# The inner loop finishes completely for each step of the outer loop.
for row in range(1, 4):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()                      # moves to a new line after each row

# A multiplication table built with nested loops
for i in range(1, 4):
    line = ""
    for j in range(1, 4):
        line += f"{i * j:3}"     # :3 pads the number to a width of 3 characters
    print(line)

# -------------------------------------------------------------------
# 9. Loop with a list comprehension
# -------------------------------------------------------------------
# A comprehension is a short loop that builds a new list in one line.
squares = [n * n for n in range(1, 6)]
print("Squares:", squares)

# A filter can be added with "if" at the end.
even_squares = [n * n for n in range(1, 11) if n % 2 == 0]
print("Even squares:", even_squares)

# -------------------------------------------------------------------
# 10. Summing values with a loop (accumulator pattern)
# -------------------------------------------------------------------
# An accumulator is a variable that stores a running total.
numbers = [4, 8, 15, 16, 23, 42]
running_total = 0
for n in numbers:
    running_total += n
print("Total:", running_total)
print("Same result with sum():", sum(numbers))

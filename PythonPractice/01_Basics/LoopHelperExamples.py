# Cleaner loops with enumerate() and zip()
# Both functions remove the need for manual counters and index math.
# enumerate() gives you the position and the item together.
# zip() walks through several lists at the same time.

# -------------------------------------------------------------------
# 1. The old way: a manual counter
# -------------------------------------------------------------------
fruits = ["apple", "banana", "mango"]

index = 0
for fruit in fruits:
    print(index, fruit)
    index += 1          # easy to forget or to put in the wrong place

# -------------------------------------------------------------------
# 2. enumerate(): index and item together
# -------------------------------------------------------------------
# enumerate() yields (index, item) pairs. Index starts at 0 by default.
for index, fruit in enumerate(fruits):
    print(index, fruit)

# start= changes the first number. Useful for numbered lists that start at 1.
for number, fruit in enumerate(fruits, start=1):
    print(f"{number}. {fruit}")

# -------------------------------------------------------------------
# 3. enumerate() to find the position of an item
# -------------------------------------------------------------------
# Returns the first position where the condition is True, or None if nothing matches.
target = "banana"
position = None
for index, fruit in enumerate(fruits):
    if fruit == target:
        position = index
        break               # no need to keep looking after the match
print(f"Position of {target}: {position}")

# -------------------------------------------------------------------
# 4. zip(): loop over two lists together
# -------------------------------------------------------------------
# zip() pairs the first item of each list, then the second item, and so on.
# It stops at the shortest list, so extra items in the longer list are ignored.
names = ["Asha", "Ravi", "Meera"]
scores = [82, 67, 91]

for name, score in zip(names, scores):
    print(f"{name} scored {score}")

# -------------------------------------------------------------------
# 5. zip() with enumerate() for numbered, paired output
# -------------------------------------------------------------------
for number, (name, score) in enumerate(zip(names, scores), start=1):
    print(f"{number}. {name}: {score}")

# -------------------------------------------------------------------
# 6. zip() to build a dictionary
# -------------------------------------------------------------------
# dict() turns a list of (key, value) pairs into a dictionary.
marks = dict(zip(names, scores))
print("Marks dictionary:", marks)

# -------------------------------------------------------------------
# 7. zip() with three lists
# -------------------------------------------------------------------
cities = ["Pune", "Delhi", "Mumbai"]
for name, score, city in zip(names, scores, cities):
    print(f"{name} from {city} scored {score}")

# -------------------------------------------------------------------
# 8. Unzipping: zip(*pairs) splits pairs back into separate lists
# -------------------------------------------------------------------
pairs = [("Asha", 82), ("Ravi", 67), ("Meera", 91)]
unzipped_names, unzipped_scores = zip(*pairs)     # * spreads the list of pairs into zip()
print("Names:", unzipped_names)                   # tuples, not lists
print("Scores:", unzipped_scores)

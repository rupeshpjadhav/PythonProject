# *args and **kwargs in Python
# They let a function accept any number of arguments.
#   *args   collects extra positional arguments into a TUPLE
#   **kwargs collects extra keyword arguments (name=value) into a DICTIONARY
# The names "args" and "kwargs" are only a convention. The * and ** are what matter.

# -------------------------------------------------------------------
# 1. The problem: a fixed number of parameters
# -------------------------------------------------------------------
def add_two(a, b):
    return a + b

print(add_two(1, 2))
# add_two(1, 2, 3)   # TypeError: takes 2 positional arguments but 3 were given

# -------------------------------------------------------------------
# 2. *args: any number of positional arguments
# -------------------------------------------------------------------
# Inside the function, args is a tuple holding every extra value.
def add_all(*args):
    print("Received:", args, "type:", type(args))
    return sum(args)

print("Sum of 2 numbers:", add_all(1, 2))
print("Sum of 5 numbers:", add_all(1, 2, 3, 4, 5))
print("Sum of no numbers:", add_all())    # empty tuple, so sum() gives 0

# -------------------------------------------------------------------
# 3. *args with a regular parameter first
# -------------------------------------------------------------------
# Regular parameters come first. *args collects what is left over.
def greet_everyone(greeting, *names):
    for name in names:
        print(f"{greeting}, {name}!")

greet_everyone("Hello", "Asha", "Ravi", "Meera")

# -------------------------------------------------------------------
# 4. **kwargs: any number of keyword arguments
# -------------------------------------------------------------------
# Inside the function, kwargs is a dictionary. The keys are the names used in the call.
def show_profile(**kwargs):
    print("Received:", kwargs, "type:", type(kwargs))
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

show_profile(name="Asha", city="Pune", course="Python")

# -------------------------------------------------------------------
# 5. Using both together
# -------------------------------------------------------------------
# The order must be: normal parameters, then *args, then **kwargs.
def log_event(event, *details, **options):
    print("Event:", event)
    print("  Details:", details)       # tuple of positional extras
    print("  Options:", options)       # dictionary of keyword extras

log_event("login", "from mobile", "2 attempts", level="info", user="asha")

# -------------------------------------------------------------------
# 6. Passing a list or dictionary into a function with * and **
# -------------------------------------------------------------------
# This is the calling side. * spreads a list into positional values.
# ** spreads a dictionary into keyword values.
numbers = [1, 2, 3]
print("Spread list:", add_all(*numbers))          # same as add_all(1, 2, 3)

settings = {"name": "Ravi", "city": "Delhi"}
show_profile(**settings)                          # same as show_profile(name="Ravi", city="Delhi")

# -------------------------------------------------------------------
# 7. A practical use: wrapping a function
# -------------------------------------------------------------------
# A wrapper accepts any arguments and passes them on unchanged.
def run_with_logging(func, *args, **kwargs):
    print(f"Calling {func.__name__} with {args} and {kwargs}")
    result = func(*args, **kwargs)     # pass everything through to the real function
    print("Result:", result)
    return result

def multiply(a, b=1):
    return a * b

run_with_logging(multiply, 4, b=5)

# -------------------------------------------------------------------
# 8. Optional keyword arguments with a default
# -------------------------------------------------------------------
# kwargs.get() returns a default when the caller did not provide a value.
def create_user(username, **kwargs):
    role = kwargs.get("role", "viewer")       # "viewer" is used if role was not given
    active = kwargs.get("active", True)
    print(f"{username}: role={role}, active={active}")

create_user("asha")
create_user("ravi", role="admin", active=False)

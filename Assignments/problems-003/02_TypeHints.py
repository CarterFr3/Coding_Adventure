# Learn how to add type hints to a function, so you (and anyone reading your code) know what goes in and what comes out


# A type hint is a note on the def line that says what type each parameter is, and what type gets returned.
#
#   Without type hints:   def add(a, b):
#   With type hints:      def add(a: int, b: int) -> int:
#                                   ^^^^^   ^^^^^    ^^^^^^
#                              a is an int  b too   returns an int
#
# The common types:
#   int          a whole number          5
#   float        a decimal number        3.5
#   str          text                    "hello"
#   bool         True or False           True
#   list[int]    a list of ints          [1, 2, 3]
#   list[str]    a list of strings       ["a", "b"]
#   dict[str, int]  a dict with string keys and int values   {"burger": 8}
#   None         nothing - used when a function doesn't return anything


# Step 1: Every function below already works. Your only job is to add the type hints to each def line.
# Read what the function does and what it returns, then decide the types.
# Don't change anything inside the functions.

### Your code here

def shout(word: str) -> str: # Just a word so string
    return word.upper()


def double(n: int) -> int: # int times and int will return an int
    return n * 2


def is_adult(age: int) -> bool: # age is solid number so int
    return age >= 18


def average(numbers: list[int]) -> float: # picked list because it ended with an s so I would assume there is a list of numbers. ## Was actually a float for a return due to the equation
    return sum(numbers) / len(numbers)


def describe_pet(name: str, age: int) -> str: # Not confident 
    return f"{name} is {age} years old"


def count_letters(words: list[str]) -> dict[str, int]: # Not confident ## Didnt read the hint for dict from before. Whoops
    counts = {}
    for word in words:
        counts[word] = len(word)
    return counts


def print_menu(menu: dict[str, int]) -> None: # No return function so I assume no type hint
    for item in menu:
        print(item, "costs", menu[item])

### End of your code


# Step 2: Answer these in your own words. Predict BEFORE you run anything.
#
# Question: print_menu never says "return". What type did you give it, and why?
# > I didn't give it anything
#
# Question: double is meant for ints. What do you think double("ha") gives back? Try it with a print.
# > Would return a string so str
#
# Question: Did Python stop you in that last question? What does that tell you about what type hints do
# (and don't do)?
# > Assertion Error is what it gave me
#
# Question: Why is it still worth writing type hints if Python doesn't check them?
# > To help when someone that reads your codes to know what the inputs are going to be and what the return might be if there is a return


# The tests below read the type hints you wrote. You don't need to understand how __annotations__ works,
# just know that it's how Python stores your type hints.

assert shout.__annotations__ == {"word": str, "return": str}, f"shout: check your hints, got {shout.__annotations__}"
assert double.__annotations__ == {"n": int, "return": int}, f"double: check your hints, got {double.__annotations__}"
assert is_adult.__annotations__ == {"age": int, "return": bool}, f"is_adult: check your hints, got {is_adult.__annotations__}"
assert average.__annotations__ == {"numbers": list[int], "return": float}, f"average: check your hints, got {average.__annotations__}"
assert describe_pet.__annotations__ == {"name": str, "age": int, "return": str}, f"describe_pet: check your hints, got {describe_pet.__annotations__}"
assert count_letters.__annotations__ == {"words": list[str], "return": dict[str, int]}, f"count_letters: check your hints, got {count_letters.__annotations__}"
assert print_menu.__annotations__ == {"menu": dict[str, int], "return": None}, f"print_menu: check your hints, got {print_menu.__annotations__}"

print("All tests passed!")

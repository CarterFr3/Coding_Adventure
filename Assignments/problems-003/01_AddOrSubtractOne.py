# Learn how to write a function definition from scratch
#
# There is no def line this time. You write the whole function yourself:
#   1. def + the function name
#   2. the parameters in the parentheses
#   3. a colon : at the end of the line
#   4. the indented body
#   5. a return with the answer
#
# The tests at the bottom will crash with a NameError until your function exists - that's expected.


# Requirements:
#   Function name:  add_or_subtract_one
#   Parameter 1:    number      - an int
#   Parameter 2:    should_add  - a bool (True or False)
#   Returns:        an int
#
#   If should_add is True,  return number + 1
#   If should_add is False, return number - 1
#
#   add_or_subtract_one(5, True)   -> 6
#   add_or_subtract_one(5, False)  -> 4
#
# Hint: look at the def lines in the other problems if you get stuck on how to start
# Bonus: add type hints like the other problems have, e.g. (number: int, ...) -> int

### Your code here
def add_or_subtract_one(number: int, should_add: bool):
    if should_add == True:
        return number + 1
    else:
        return number -1

print(add_or_subtract_one)
### End of your code


assert add_or_subtract_one(5, True) == 6, f"Expected 6, but got {add_or_subtract_one(5, True)}"
assert add_or_subtract_one(5, False) == 4, f"Expected 4, but got {add_or_subtract_one(5, False)}"
assert add_or_subtract_one(0, False) == -1, f"Expected -1, but got {add_or_subtract_one(0, False)}"
assert add_or_subtract_one(99, True) == 100, f"Expected 100, but got {add_or_subtract_one(99, True)}"

print("All tests passed!")

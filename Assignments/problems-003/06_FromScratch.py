# Learn how to write a whole function yourself, starting from just a description
#
# This time there is no def line given to you. You write everything: the name, the parameters,
# the type hints, the body, and the return.
#
# The tests at the bottom will crash with a NameError until your functions exist - that's expected.


# Function 1: count_vowels
#   Takes in a word (a string)
#   Returns how many vowels (a, e, i, o, u) are in it
#   It should work for uppercase letters too
#
#   count_vowels("banana") -> 3
#   count_vowels("SKY")    -> 0
#   count_vowels("Apple")  -> 2
#
# Hint: you can loop over a string one letter at a time: for letter in word:
# Hint: "hello".lower() gives "hello" in all lowercase
# Hint: if letter in "aeiou": checks if a letter is a vowel

### Your code here



### End of your code


# Function 2: longest_word
#   Takes in a list of words
#   Returns the longest word in the list
#   If two words tie, return whichever one came first
#   If the list is empty, return an empty string ""
#
#   longest_word(["cat", "giraffe", "dog"])  -> "giraffe"
#   longest_word(["hi", "yo"])               -> "hi"
#   longest_word([])                         -> ""
#
# Hint: len("giraffe") gives 7

### Your code here



### End of your code


# Function 3: shout
#   Takes in a sentence, and a number of exclamation marks that DEFAULTS to 1
#   Returns the sentence in all uppercase with that many "!" on the end
#
#   shout("hello")      -> "HELLO!"
#   shout("let's go", 3) -> "LET'S GO!!!"
#
# Hint: "!" * 3 gives "!!!"

### Your code here



### End of your code


assert count_vowels("banana") == 3, f"Expected 3, but got {count_vowels('banana')}"
assert count_vowels("SKY") == 0, f"Expected 0, but got {count_vowels('SKY')}"
assert count_vowels("Apple") == 2, f"Expected 2, but got {count_vowels('Apple')}"
print("count_vowels passed all tests!")

assert longest_word(["cat", "giraffe", "dog"]) == "giraffe", f"Expected 'giraffe', but got {longest_word(['cat', 'giraffe', 'dog'])!r}"
assert longest_word(["hi", "yo"]) == "hi", f"Expected 'hi', but got {longest_word(['hi', 'yo'])!r}"
assert longest_word([]) == "", f"Expected '', but got {longest_word([])!r}"
print("longest_word passed all tests!")

assert shout("hello") == "HELLO!", f"Expected 'HELLO!', but got {shout('hello')!r}"
shouted = shout("let's go", 3)
assert shouted == "LET'S GO!!!", f"Expected \"LET'S GO!!!\", but got {shouted!r}"
print("shout passed all tests!")

print("All tests passed!")

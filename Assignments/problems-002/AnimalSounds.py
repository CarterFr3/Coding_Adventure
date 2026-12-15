# Learn how to use if statements to pick what a function returns


def animal_sound(animal: str) -> str:
    sound = "???"

    # Change sound based on which animal it is:
    #   "dog" -> "woof"
    #   "cat" -> "meow"
    #   "cow" -> "moo"
    # Any other animal should stay "???"
    # Hint: use == to check if two strings are the same

    ### Your code here
    if animal == "dog": # If animal is == to dog
        sound = "woof" # Replace sound with woof
    elif animal == "cat": # If animal is == to cat
        sound = "meow" # Replace sound with meow
    elif animal == "cow": # If animal is == to cow
        sound = "moo" # Replace sound with moo
    else:
        sound = sound # return sound (could be a better way to do this but idk)
    



    ### End of your code

    return sound


assert animal_sound("dog") == "woof", f"Expected woof, but got {animal_sound('dog')}"
assert animal_sound("cat") == "meow", f"Expected meow, but got {animal_sound('cat')}"
assert animal_sound("cow") == "moo", f"Expected moo, but got {animal_sound('cow')}"
assert animal_sound("fish") == "???", f"Expected ???, but got {animal_sound('fish')}"

print("All tests passed!")

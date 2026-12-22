import random

dice = random.randint(1, 100)

def chance_to_win() -> int:

    while True: # Keeps Repeating until a valid answer is given
        chances = int(input("What Percent of winning do you want? 2-98: "))
        if chances >= 2 and chances <= 98: # Based on what stake has, you can't go below 2 or above 98
            return chances
        else:
            print("Has to be between 2 and 98")


def percentage(chances: int) -> float:
    division = 100 # Taking this divided by the chance of winning gives you your potential multiplier
    percentage = round(division/chances, 2)
    return f"Winning Multiplier is: {percentage}"

    
print(percentage(chance_to_win()))

    

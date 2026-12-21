import random

dice1 = [1, 2, 3, 4, 5, 6] 
dice2 = [1, 2, 3, 4, 5, 6]
# Would need to figure out how to make these into dicts whether through builtins or not. 

def dice_roll(dice1: list[int], dice2: list[int]) -> int:
    first_dice = random.choice(dice1)
    second_dice = random.choice(dice2)  
    add_up = first_dice + second_dice 

    return f"First Dice: {first_dice}\nSecond Dice: {second_dice} \nWith a total value of: *{add_up}*"

print(dice_roll(dice1, dice2))

# There is probs a better way to do all this but this is what i am writing for now
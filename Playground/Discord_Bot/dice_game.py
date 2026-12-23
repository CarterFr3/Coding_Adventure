import random

dice = random.randint(1, 100)
hundo = 100

def chance_to_win() -> int:

    while True: # Keeps Repeating until a valid answer is given
        
        chances = int(input("What Percent of winning do you want? 2-98: "))
        if chances >= 2 and chances <= 98: # Based on what stake has, you can't go below 2 or above 98
            roll_over = hundo - chances
            return roll_over
        else:
            print("Has to be between 2 and 98")


def percentage(chances: int) -> float:
     # Taking this divided by the chance of winning gives you your potential multiplier
    percentage = round(hundo/chances, 2)
    return f"Winning Multiplier is: {percentage} - {chances}"

    

def roll_dice(dice: int) -> int:
    return f"Dice landed on: {dice}"



def logic(dice: int, chances: int):
    while True:
        dice = random.randint(1, 100)       # new roll every round
        print(roll_dice(dice))              # your function shows the roll

        if chances <= dice:
            print("Win")
        else:
            print("Lost")

        answer = input("Continue (y), change odds (c), or exit (n)? ").lower()
        if answer == "n":
            break                           # leaves the loop, game over
        elif answer == "c":
            chances = chance_to_win()       # ask for new odds, keep playing
        

print(logic(dice, chance_to_win()))
print(roll_dice(dice))
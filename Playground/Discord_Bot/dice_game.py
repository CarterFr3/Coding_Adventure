import random

dice = random.randint(1, 100)

def chance_to_win():

    while True:
        chances = int(input("What Percent of winning do you want? 2-98: "))
        if chances >= 2 and chances <= 98:
            return chances
        else:
            print("Has to be between 2 and 98")


def percentage(chances: int):
    division = 100
    percentage = round(division/chances, 2)
    return f"Winning Multiplier is: {percentage}"

    
print(percentage(chance_to_win()))

    

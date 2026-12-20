import random

# Using random to choose between heads or tails
coin = ["head", "tails"]
def coin_flip(coin: list[str]) -> str:
    return random.choice(coin) # used return because it will be used for another function later on

print(coin_flip(coin))
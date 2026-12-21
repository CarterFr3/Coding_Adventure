import random

deck_value = {
    '2': 2, 
    '3': 3, 
    '4': 4, 
    '5': 5, 
    '6': 6, 
    '7': 7, 
    '8': 8, 
    '9': 9, 
    '10': 10, 'J': 10, 'Q': 10, 'K': 10, 
    'A': 11 # Will need to also have this be 1
}

deck = list(deck_value.keys()) * 4
print(len(deck), deck.count("A"))   # should print 52 4

random.shuffle(deck)

player_hand = [] # Stores the values for the player
dealer_hand = [] # Stores the values for the player
def deal_card(deck: dict[str, int]) -> list[str]:
    return deck.pop() # Take the card from the deck



player_hand.append(deal_card(deck)) # Takes the card from the deck and appends it to the variable 
dealer_hand.append(deal_card(deck))  #          vvvvvvvvvvvv
player_hand.append(deal_card(deck))
dealer_hand.append(deal_card(deck))
# Displays a list of for both player and dealer
print(player_hand, dealer_hand, len(deck)) # Shows the cards for both dealer and player and how many are left. Will have it so once there is no more cards left, it will need to reshuffle


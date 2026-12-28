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
print(f"Players Hand: {player_hand}, Dealers Hand: {dealer_hand}") # Shows the cards for both dealer and player

def hand_value_player(hand: dict[str, int]) -> int:
    player_total = 0

    for card in hand:
        player_total += deck_value[card] 

    return player_total   


def hand_value_dealer(hand: dict[str, int]) -> int:
    dealer_total = 0
    for card in hand:
        dealer_total += deck_value[card]
    return dealer_total  


print(f"Player Hand Value: {hand_value_player(player_hand)}")
print(f"Dealer Hand Value: {hand_value_dealer(dealer_hand)}")

def actions(value, dealer_value):

    # Player's turn: keep asking until they stand, bust, or hit 21 
    while True:
        
        if value == 21:
            print("You're at 21")
            break 
        elif dealer_value == 21:
            break
        action = input(f"You are showing {value}, do you want to hit or stand? ").lower()

        if action == "hit":
            card = deal_card(deck)
            player_hand.append(card)
            value = hand_value_player(player_hand)
            print(f"You drew {card}. Your hand is now {value}")

        if value > 21:
            print("You drew too many, you busted")
            break                    
                            

        elif action == "stand":
            break                          # stand ends the player's turn

        else:
            print("Please type hit or stand")   # anything else asks again



    if value <= 21:
        dealer_value = hand_value_dealer(dealer_hand)

    while dealer_value < 17:           # dealer must draw until 17 or more
        card_dealer = deal_card(deck)
        dealer_hand.append(card_dealer)
        dealer_value = hand_value_dealer(dealer_hand)
        print(f"Dealer drew {card_dealer}. Hand value is now {dealer_value}")

    if dealer_value > 21:
        print("Dealer busted")
    else:
        print(f"Dealer stands at {dealer_value}")

    if value > dealer_value and value <=21:
        return "Player Won"
    elif value < dealer_value:
        return"Dealer Won"
    elif value and dealer_value > 22:
        return "Both Busted but player loses"
    else:
        return "Push"

            
   


value = hand_value_player(player_hand)   # score the two starting cards
dealer = hand_value_dealer(dealer_hand)
final_value = actions(value, dealer)             # player hits or stands
print(final_value)
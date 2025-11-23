import random 

class Cards:
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
    values = {"2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "Jack":10, "Queen":10, "King":10, "Ace":11}

yn = input("Welcome to BlackJack! would you like to play? y/n:")
yn = yn.upper()
if yn == "N":
    print("Scared to play lol")
    exit()
elif yn == "Y":
    print("lets play!")
else:
    print("Invalid input, exiting game.")
    exit()

def deal_card():
    rank = random.choice(Cards.ranks)
    suit = random.choice(Cards.suits)
    card = {"rank": rank, "suit": suit}
    return card
play_again = True

while play_again:

    # Deal initial cards
    card1 = deal_card()
    card2 = deal_card()
    card3 = deal_card()
    card4 = deal_card()

    # Player totals
    player_total_value = Cards.values[card1["rank"]] + Cards.values[card2["rank"]]
    dealer_total_value = Cards.values[card3["rank"]] + Cards.values[card4["rank"]]

    # Display cards
    print("The two cards you pulled are", card1["rank"], "of", card1["suit"], "and", card2["rank"], "of", card2["suit"])
    print("Your total value is", player_total_value)
    print("Dealer has a hidden card and a", card4["rank"], "of", card4["suit"])
    print("Dealer's visible total value is", Cards.values[card4["rank"]])

    # Player turn
    player_busted = False
    while True:
        choice = input("Would you like to 'hit' or 'stand'? ").lower()
        if choice == "hit":
            new_card = deal_card()
            new_value = Cards.values[new_card["rank"]]
            player_total_value += new_value
            print("You drew:", new_card["rank"], "of", new_card["suit"])
            print("Your new total value is:", player_total_value)
            if player_total_value > 21:
                print("You busted! Your total is", player_total_value, "Better luck next time.")
                player_busted = True
                break
        elif choice == "stand":
            print("You chose to stand. Your final value is:", player_total_value)
            break
        else:
            print("Invalid choice. Please enter 'hit' or 'stand'.")

    # Dealer turn
    if not player_busted:
        while dealer_total_value < 17:
            new_card = deal_card()
            new_value = Cards.values[new_card["rank"]]
            dealer_total_value += new_value
            print("Dealer drew:", new_card["rank"], "of", new_card["suit"])
            if dealer_total_value > 21:
                print("Dealer busted! Dealer's total:", dealer_total_value)
                break

        # Determine winner
        if dealer_total_value > 21 or dealer_total_value < player_total_value:
            print("You WIN! Your total:", player_total_value, "Dealer's hand:", dealer_total_value)
        elif dealer_total_value > player_total_value:
            print("You LOSE! Your total:", player_total_value, "Dealer's hand:", dealer_total_value)
        else:
            print("It's a TIE! Your total:", player_total_value, "Dealer's hand:", dealer_total_value)

    # Ask if player wants to play again
    again = input("\nDo you want to play another round? (y/n): ").lower()
    if again != "y":
        play_again = False
        print("Thanks for playing Blackjack!")



#SINGLE ROUND CODE BELOW FOR REFERENCE#

# card1 = deal_card()
# card2 = deal_card()
# card3 = deal_card()
# card4 = deal_card()

# #player cards#
# value1 = Cards.values[card1["rank"]]
# value2 = Cards.values[card2["rank"]]

# #dealer cards#
# value3 = Cards.values[card3["rank"]]
# value4 = Cards.values[card4["rank"]]

# #player and dealer total values being added#
# player_total_value = value1 + value2
# dealer_total_value = value3 + value4

# #display of cards and values#
# print("The two cards you pulled are", card1["rank"], "of", card1["suit"], "and", card2["rank"], "of", card2["suit"])
# print("Your total value is", player_total_value)
# print()
# print("Dealer has a hidden card and a", card4["rank"], "of", card4["suit"])
# print("Dealer's visible total value is", value4)

# while True:
    
    
#     # Ask player for action
#     choice = input("Would you like to 'hit' or 'stand'? ").lower()
    
#     if choice == "hit":
#         # Deal a new card
#         new_card = deal_card()
#         new_value = Cards.values[new_card["rank"]]
#         player_total_value += new_value
        
#         print("You drew:", new_card["rank"], "of", new_card["suit"])
#         print("Your new total value is:", player_total_value)
#         # Check if player busted
#         if player_total_value > 21:
#             print("You busted! Your total is", player_total_value, "Better luck next time.")
#             exit()
    
#     elif choice == "stand":
#         print("You chose to stand. Your final value is:", player_total_value)
#         break
    
#     else:
#         print("Invalid choice. Please enter 'hit' or 'stand'.")

# while dealer_total_value < 17:
#     new_card = deal_card()
#     new_value = Cards.values[new_card["rank"]]
#     dealer_total_value += new_value
#     print("Dealer drew:", new_card["rank"], "of", new_card["suit"])
    
#     if dealer_total_value > 21:
#         print("Dealer busted! Dealer's total:", dealer_total_value)
#         break

# if dealer_total_value < player_total_value:
#     print("You WIN! Your total:", player_total_value, "Dealer's hand:", dealer_total_value)
# elif dealer_total_value > player_total_value:
#     print("You LOSE! Your total:", player_total_value, "Dealer's hand:", dealer_total_value)
# elif dealer_total_value == player_total_value:
#     print("It's a TIE! Your total:", player_total_value, "Dealer's hand:", dealer_total_value)









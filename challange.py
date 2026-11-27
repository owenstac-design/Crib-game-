import random

# DEFINITIONS

A=1
K=10
J=10
Q=10
SUITS = ["Spades","Hearts","Diamonds","Clubs"]
NUMBERS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

# FUNCTIONS

def create_deck():
    return [f"{rank}_of_{suit}"
            for suit in SUITS
            for rank in NUMBERS]

def shuffle(deck):
    random.shuffle(deck)
    return deck

def ask_yes_no(question):
    while True:
        answer = input(f"{question} (Yes/No): ").strip().lower()
        if answer in ("y,yes,ye,ya,yea,yeah"):
            return True
        elif answer in ("n,no,na,nope"):
            return False
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

def deal(deck, card_count):
    global player_hand, dealer_hand, crib_hand
    for i in range(card_count):
        card = deck.pop()
        if i % 2 == 0:
            player_hand.append(card)
        else:
            dealer_hand.append(card)

def display():
    global player_hand, dealer_hand, crib_hand
    print("Player:", player_hand)
    print("Dealer:", dealer_hand)


player_hand = []
dealer_hand = []
crib_hand = []

while True:
    play_game = ask_yes_no("Do you want to play Crib")
    if play_game == True:
        deck = shuffle(create_deck())
        deal(deck,12)
        display()
    else:
        print("BYE")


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

def card_value(card):
    num = card.split("_of_")
    if num[0] == "A":
        return 1
    elif num[0] == "J" or num[0] == "Q" or num[0] == "K":
        return 10
    else:
        return int(num[0])

def display():
    global player_hand, dealer_hand, crib_hand, shared_card
    print(f"SCORE: Player-{score['player']}  Dealer-{score['dealer']}")
    print("Player:", player_hand)
    print("Dealer:", dealer_hand)
    print("Crib:", crib_hand)
    print("Shared Card:", shared_card)

def reset_hands():
    global player_hand, dealer_hand, crib_hand, shared_card
    player_hand = []
    dealer_hand = []
    crib_hand = []
    shared_card = ""

score = {"player": 0,"dealer": 0}
player_hand = []
dealer_hand = []
crib_hand = []
shared_card = ""
while True:
    play_game = ask_yes_no("Do you want to play Crib")
    if play_game == True:
        reset_hands()
        deck = shuffle(create_deck())
        deal(deck,12)
        display()
        #ask player to discard 2 cards
        crib = input("Pick 2 cards 1,2,3,4,5,6 to put in the Crib (ex 1 4):")
        for card in crib.split():
            pc = player_hand.pop(int(card)-1)
            crib_hand.append(pc)
            dc = dealer_hand.pop(int(card)-1)
            crib_hand.append(dc)
        shared_card = deck.pop()
        display()
        # counting game
        p_copy = player_hand[:]
        d_copy = dealer_hand[:]
        count = 0
        last_played = "player"
        while len(p_copy) + len(d_copy) > 0:
            print("Count this round:", count)
            if len(p_copy) > 0:
                print("Player:", p_copy)
                played = input("Pick one card you want to play (1,2,3,4)")
                count += card_value(p_copy.pop(int(played)-1))
                last_played = "player"
                print("Count this round:", count)
                if count == 15:
                    score[last_played] += 2
            #dealer plays or pass (dealer must play)
            if len(d_copy) > 0:
                for c in d_copy:
                    if count + card_value(c) <= 31:
                        print("Dealer played: ", c)
                        last_played = "dealer"
                        d_copy.pop(d_copy.index(c))
                        count += card_value(c)
                        if count == 15:
                            score[last_played] += 2
                        break
                print("Count this round:", count)
            #if nobody can play anymore or last played = 31 then score points


            can_score = False
            for c in p_copy + d_copy:
                if count + card_value(c) <= 31:
                    break
                else:
                    can_score = True

            if can_score or len(p_copy + d_copy) == 0:
                if count == 31:
                    score[last_played] += 2
                else:
                    score[last_played] += 1
                count = 0
                can_score = False
                if last_played == "player":
                    last_played = "dealer"
                else:
                    last_played = "player"


        # counting hands

        display()
    else:
        print("BYE")


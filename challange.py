# I am making a game on crib
#its gong to ask if you want to play the game
game = (" So this is a game called crib and the point of this game is to get to 121 points before the other person "
 "so you will be given 6 cards each round and you will need to discard two of them to go to the crib"

 " before you start playing the dealer flips over the top card of thr deck and if it is a jack you score 2 points"
 
 " before you even do anything "
 "Cards 2-10 count for there initial value "
 "all the king, Jack, Queen, are equal to 10"
"but the Ace is 1 If a player cannot play without exceeding 31, they say “Go,” and the opponent pegs 1 point." 

"If a player reaches exactly 31, they peg 2 points instead of 1."
"After a 31 is played, the opponent starts the next round with the total resetting to zero." 

"After a Go the opponent leads the next round, starting from zero."
"The player who plays the last card in the sequence gets 1 point for Go and 2 points if they reach exactly 31." 

 
"If a player cannot play a card without going over 31, they say “Go,” and the opponent pegs 1 point."
"If the opponent can play a card to make the total exactly 31, they peg 2 points instead of 1."
"After a “Go,” the opponent starts the next round, with the total resetting to zero." 
"The player who plays the last card in the sequence pegs 1 point for Go and 2 points if they reach 31."
        "")



def ask_yes_no(question):
    print(question)
    while True:
        answer = input(f"{question} (Yes/No): ").strip().lower()
        if answer in ("y,yes,ye,ya,yea,yeah"):
            return True
        elif answer in ("n,no,na,nope"):
            return False
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
ask_yes_no("Do you want to play Crib")


A=1
K=10
J=10
Q=10
suit = ["Spades,Hearts,Diamonds,Clubs"]
NUMBER = ["A, 2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K"]
deck = [f"{NUMBER} of {suit}" for suit in suit for NUMBER in NUMBER]

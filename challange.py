import itertools
import random
from itertools import combinations

# DEFINITIONS
CARD_DEFS = [
    (1, "A", 1),
    (2, "2", 2),
    (3, "3", 3),
    (4, "4", 4),
    (5, "5", 5),
    (6, "6", 6),
    (7, "7", 7),
    (8, "8", 8),
    (9, "9", 9),
    (10, "10", 10),
    (11, "J", 10),
    (12, "Q", 10),
    (13, "K", 10),
]
SUITS = ["S","H","D","C"]
SUIT_SYMBOLS = {"H": "♥", "D": "♦", "C": "♣", "S": "♠"}

# FUNCTIONS

def create_deck():
    return [
        (order, name, value, suit)
        for (order, name, value), suit in itertools.product(CARD_DEFS, SUITS)
    ]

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
    global player_hand, cpu_hand, crib_hand
    for i in range(card_count):
        card = deck.pop()
        if i % 2 == 0:
            player_hand.append(card)
        else:
            cpu_hand.append(card)

def card_value(card):
    order, name, value, suit = card
    return value

def display():
    global player_hand, cpu_hand, crib_hand, shared_card, player_crib
    print("Dealer: ", "Player" if player_crib == True else "CPU")
    print(f"SCORE: Player-{score['Player']}  CPU-{score['CPU']}")
    print("Player:", display_hand(player_hand))
    print("CPU:", display_hand(cpu_hand))
    print("Crib:", display_hand(crib_hand))
    print("Shared Card:", display_card(shared_card))

def display_card(card):
    if card:
        order, name, value, suit = card
        return f"{name}{SUIT_SYMBOLS[suit]}"
    else:
        return ""

def display_hand(hand):
    return " ".join(display_card(card) for card in hand)

def reset_hands():
    global player_hand, cpu_hand, crib_hand, shared_card, player_crib
    player_hand = []
    cpu_hand = []
    crib_hand = []
    shared_card = ""
    player_crib = not player_crib

def score_pegging_play(stack):
    """
    Evaluates points scored by the LAST card played onto `stack`.
    `stack` is a list of (order, name, value, suit) tuples in play order.
    """
    if not stack:
        return 0

    points = 0

    # 1. Check 15 or 31 using index 2 (value)
    total = sum(card[2] for card in stack)
    if total ==  15:
        points += 2

    # 2. Check Pairs / Three / Four of a Kind using index 0 (order)
    _, group = next(itertools.groupby(reversed(stack), key=lambda c: c[0]))
    same_rank_count = len(list(group))

    pair_scores = {1: 0, 2: 2, 3: 6, 4: 12}
    points += pair_scores.get(same_rank_count, 0)

    # 3. Check Runs (longest contiguous suffix of length >= 3) using index 0 (order)
    slices = (stack[-n:] for n in range(3, len(stack) + 1))
    valid_runs = [
        len(s)
        for s in slices
        if (orders := sorted(c[0] for c in s))
        == list(range(orders[0], orders[0] + len(s)))
    ]
    if valid_runs:
        points += max(valid_runs)

    return points

def score_hand(hand, cut_card, is_crib=False):
    """
    hand: list of 4 card tuples
    cut_card: 1 card tuple
    """
    all_cards = hand + [cut_card]
    score = 0

    # 1. Fifteens (2 points each)
    # Check all subsets of size 2 through 5
    for r in range(2, 6):
        for combo in combinations(all_cards, r):
            if sum(card[2] for card in combo) == 15:
                score += 2

    # 2. Pairs (2 points each)
    # Check all combinations of 2 cards for matching rank_order
    for c1, c2 in combinations(all_cards, 2):
        if c1[0] == c2[0]:
            score += 2

    # 3. Runs (1 point per card in the longest valid run(s))
    # Check largest possible subsets first (5, then 4, then 3)
    for r in range(5, 2, -1):
        run_points = 0
        for combo in combinations(all_cards, r):
            ranks = sorted(card[0] for card in combo)
            # Check if ranks are strictly consecutive
            if all(ranks[i] + 1 == ranks[i + 1] for i in range(r - 1)):
                run_points += r
        if run_points > 0:
            score += run_points
            break  # Stop once longest runs are found (prevents sub-runs)

    # 4. Flush (4 or 5 points)
    hand_suits = {card[3] for card in hand}
    if len(hand_suits) == 1:
        if cut_card[3] == hand[0][3]:
            score += 5
        elif not is_crib:  # Crib flushes require all 5 cards to match
            score += 4

    # 5. His Nobs (1 point)
    # Jack in hand matching the suit of the cut card
    for card in hand:
        if card[1] == "J" and card[3] == cut_card[3]:
            score += 1

    return score

score = {"Player": 0,"CPU": 0}
player_hand = []
cpu_hand = []
crib_hand = []
shared_card = ""
player_crib = True
while True:
    play_game = ask_yes_no("Do you want to play Crib")
    if play_game == True:
        reset_hands()
        deck = shuffle(create_deck())
        deal(deck,12)
        display()
        #ask player to discard 2 cards
        while True:
            crib = input("Pick 2 cards 1,2,3,4,5,6 to put in the Crib (ex 1 4): ")
            try:
                picks = [int(c) for c in crib.split()]
                if len(picks) == 2 and picks[0] != picks[1] and all(1 <= p <= 6 for p in picks):
                    break
            except ValueError:
                pass
            print("Invalid input. Enter two different numbers between 1 and 6.")

        for idx in sorted([p - 1 for p in picks], reverse=True):
            crib_hand.append(player_hand.pop(idx))

        crib_hand.append(cpu_hand.pop())
        crib_hand.append(cpu_hand.pop())

        shared_card = deck.pop()
        if shared_card[1] == "J":
            s = 2
            if player_crib == True:
                score["Player"] += s
                print(f"Player scored 2 for Jack")
            else:
                score["CPU"] += s
                print(f"CPU scored {s} for Jack")
        display()
        # counting game
        p_copy = player_hand[:]
        d_copy = cpu_hand[:]
        count = 0
        stack = []
        last_played = "Player"
        counter = 0
        while len(p_copy) + len(d_copy) > 0:
            counter += 1
            print("Count this round:", count)

            if player_crib and counter == 1:
                skip = True
            else:
                skip = False

            if not skip:
               if len(p_copy) > 0:
                    print("Player:", display_hand(p_copy))
                    while True:
                        played = input(f"Pick one card you want to play (1-{len(p_copy)}): ")
                        try:
                            idx = int(played) - 1
                            if 0 <= idx < len(p_copy):
                                break
                            print(f"Please enter a number between 1 and {len(p_copy)}.")
                        except ValueError:
                            print("Invalid input. Please enter a number.")

                    c = p_copy.pop(idx)
                    stack.append(c)
                    count += card_value(c)
                    last_played = "Player"
                    print("Count this round:", count)
                    s = score_pegging_play(stack)
                    print(f"Player scored {s}")
                    score[last_played] += s

            #dealer plays or pass (dealer must play)
            if len(d_copy) > 0:
                for c in d_copy:
                    if count + card_value(c) <= 31:
                        print("CPU played: ", display_card(c))
                        last_played = "CPU"
                        dc = d_copy.pop(d_copy.index(c))
                        stack.append(dc)
                        count += card_value(c)
                        s = score_pegging_play(stack)
                        print(f"CPU scored {s}")
                        score[last_played] += s
                        break
                print("Count this round:", count)
            #if nobody can play anymore or last played = 31 then score points


            can_score = False
            for c in p_copy + d_copy:
                if count + card_value(c) <= 31:
                    break
                else:
                    can_score = True

            if can_score or len(p_copy + d_copy) == 0 or count == 31:
                if count == 31:
                    s = 2
                    score[last_played] += s
                else:
                    s = 1
                    score[last_played] += s
                print(f"{last_played} scored {s}")
                count = 0
                stack = []
                can_score = False
                if last_played == "Player":
                    last_played = "CPU"
                else:
                    last_played = "Player"



        # counting hands
        if player_crib == True:
            score["CPU"] += score_hand(cpu_hand, shared_card)
            score["Player"] += score_hand(player_hand, shared_card)
            score["Player"] += score_hand(crib_hand, shared_card, True)
        else:
            score["Player"] += score_hand(player_hand, shared_card)
            score["CPU"] += score_hand(cpu_hand, shared_card)
            score["CPU"] += score_hand(crib_hand, shared_card, True)

        display()

        if score["Player"] > 120:
            print("Congratulations you have won the game!")
            break
        if score["CPU"] > 120:
            print("You have lost the game!")
            break


    else:
        print("BYE")


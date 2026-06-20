import random
import sys

HEARTS = '♥'
DIAMONDS = '♦'
SPADES = '♠'
CLUBS = '♣'
HIDDEN = 'hidden'

def create_deck():
    deck = []

    for suit in [HEARTS, DIAMONDS, SPADES, CLUBS]:
        for num in range(2,11):
            deck.append((str(num), suit))

        for face in ['J','Q','K','A']:
            deck.append((face, suit))

    random.shuffle(deck)
    return deck

def hand_value(hand):
    total = 0
    aces = 0

    for card in hand:
        rank = card[0]

        if rank == 'A':
            aces += 1
        elif rank in ['J','Q','K']:
            total += 10
        else: 
            total += int(rank)

    total += aces
    while aces > 0 and total + 10 <= 21:
        total += 10
        aces -= 1

    return total

def show_cards(cards):
    lines = ['', '', '', '', '']

    for card in cards:
        lines[0] += ' ___  '

        if card == HIDDEN:
            lines[1] += '|## | '
            lines[2] += '|###| '
            lines[3] += '|_##| '
        else:
            rank, suit = card

            lines[1] += f'|{rank:<2} | '
            lines[2] += f'| {suit} | '
            lines[3] += f'|_{rank:>2}| '

    for line in lines:
        print(line)

def show_hands(player, dealer, reveal = False):
    print()

    if reveal:
        print(f"Dealer ({hand_value(dealer)})")
        show_cards(dealer)
    else:
        print("Dealer (?)")
        show_cards([HIDDEN] + dealer[1:])

    print(f"\nPlayer ({hand_value(player)})")
    show_cards(player)

def place_bet(balance):
    while True:
        bet = input(f"\nYou have ${balance}. Bet amount (or QUIT): ").strip()

        if bet.upper() == "QUIT":
            print("Thanks for playing!")
            sys.exit()

        if bet.isdigit():
            bet = int(bet)

            if 1 <= bet <= balance:
                return bet
        
        print("Invalid bet")

def get_move(can_double):
    while True:
        if can_double:
            move = input("(H)it, (S)tand, (D)ouble: ").upper()
        else:
            move = input("(H)it or (S)tand").upper()

        if move in ["H", "S"]:
            return move
        
        if can_double and move == "D":
            return move
        
def play_round(balance):
    deck = create_deck()

    bet = place_bet(balance)

    player = [deck.pop(), deck.pop()]
    dealer = [deck.pop(), deck.pop()]

    doubled = False

    while True:
        show_hands(player, dealer)

        if hand_value(player) > 21:
            break

        move = get_move(len(player) == 2 and balance > bet)

        if move == 'D':
            extra = min(bet, balance - bet)

            if extra > 0:
                bet += extra
                doubled = True
                print(f"Bet doubled to ${bet}")

        if move in ['H','D']:
            card = deck.pop()
            player.append(card)

            print(f"\nYou drew {card[0]}{card[1]}")

            if hand_value(player) > 21:
                break

        if move == 'S' or doubled:
            break
    if hand_value(player) <= 21:
        while hand_value(dealer) < 17:
            print("\nDealer draws a card...")
            dealer.append(deck.pop())

    print("\nFinal Hands:")
    show_hands(player, dealer, True)

    player_score = hand_value(player)
    dealer_score = hand_value(dealer)

    if player_score > 21:
        print("\nBust! You lose.")
        return balance - bet
    if dealer_score > 21:
        print(f"\nDealer busted. You win$ {bet}!")
        return balance + bet
    if player_score > dealer_score:
        print(f"\nYou win ${bet}")
        return balance + bet
    if player_score < dealer_score:
        print(f"\nYou lose ${bet}!")
        return balance - bet
    
    print("\nPush. It's a tie.")
    return balance

def main():
    print("=" * 40)
    print("BLACKJACK")
    print("Try to get as close as 21 without going over.")
    print("Face cards = 10")
    print("Ace = 1 or 11")
    print()

    balance = 5000

    while balance > 0:
        balance = play_round(balance)

        print(f"\nCurrent balance: ${balance}")

        again = input("\nPlay again? (Y/N): ").upper()

        if again != 'Y':
            break

    print("\nGame Over.")
    print(f"You leave with ${balance}")

if __name__ == "__main__":
    main()
# blackjack

blackjack is a simple terminal based python game which follows the same rules as regular blackjack

## Features
- create_deck() creates a deck of 52 cards and randomises them
- hand_value(hand) calculates the total value of a hand
- show_cards(cards) helps show cards in an aesthetic manner to the terminal
- show_hands(player, dealer, reveal) helps hide one of the dealers cards while showing it only on the final hand
- place_bet(balance) takes bets and validates them
- get_move(can_double) reveals the moves one can make on any specific chance
- play_round() is the game loop which is then used inside the main() loop

## How to run

1. Clone the repo:

git clone https://github.com/shezanusdf/blackjack

2. Run the game

cd blackjack
python blackjack.py

## How to play

Try to get as close as 21 without going over.
face cards = 10
ace = 11 or 1



import random

suits = ["♥", "♦", "♣", "♠"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]

values = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "Jack": 11, "Queen": 12, "King": 13, "Ace": 14
}

deck = []

for suit in suits:
    for rank in ranks:
        deck.append(f"{rank} of {suit}")


random.shuffle(deck)
# print(deck)


def deal(card_deck: list[str]) -> str | None:
    if len(card_deck) > 0:
        return card_deck.pop()
    return None


def get_value(card: str) -> int:
    parts = card.split(" of ") # ["King", "♠️"]
    card_rank = parts[0] # "King"
    return values[card_rank] # 13

player_score = 0
computer_score = 0
round_num = 1

while len(deck) >= 2:
    input(f"Round {round_num} - Press Enter to flip...")

    player_card = deal(deck)
    computer_card = deal(deck)

    print(f"---Round {round_num}---")
    print(f"Player drew: {player_card}")
    print(f"Computer drew: {computer_card}")

    player_value = get_value(player_card)
    computer_value = get_value(computer_card)

    if player_value > computer_value:
        player_score += 1
        print("You win!")
    elif player_value < computer_value:
        computer_score += 1
        print("Computer wins!")
    else:
        print("It's a tie!")
    print(f"Scores: Player {player_score}, Computer {computer_score}")
    round_num += 1


print("\nGAME OVER!")
print(f"Final score: Player {player_score}, Computer {computer_score}")

if player_score > computer_score:
    print("Player wins!")
elif computer_score > player_score:
    print("Computer wins!")
else:
    print("It's a tie! No one wins!")








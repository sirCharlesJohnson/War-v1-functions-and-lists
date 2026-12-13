import random


class Card:
    VALUES: dict[str, int] = {
        "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
        "Jack": 11, "Queen": 12, "King": 13, "Ace": 14
    }

    def __init__(self, rank: str, suit: str):
        self.suit: str = suit
        self.rank: str = rank
        self.value: int = Card.VALUES[rank]

    def __str__(self) -> str:
        return f"{self.rank} {self.suit}"


class Deck:
    SUITS: list[str] = ["♥", "♦", "♣", "♠"]
    RANKS: list[str] = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]

    def __init__(self) -> None:
        self.cards: list[Card] = []
        for suit in Deck.SUITS:
            for rank in Deck.RANKS:
                self.cards.append(Card(rank, suit))

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def deal(self) -> Card:
        if len(self.cards) == 0:
            raise IndexError("Cannot deal from empty deck")
        return self.cards.pop()

    def __len__(self) -> int:
        return len(self.cards)

def play_war() -> None:
    deck = Deck()
    deck.shuffle()

    player_score = 0
    computer_score = 0
    round_num = 1

    while len(deck) >= 2:
        input(f"Round {round_num} - Press Enter to flip...")

        player_card = deck.deal()
        computer_card = deck.deal()

        print(f"---Round {round_num}---")
        print(f"Player drew: {player_card}")
        print(f"Computer drew: {computer_card}")

        if player_card.value > computer_card.value:
            player_score += 1
            print("You win!")
        elif player_card.value < computer_card.value:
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

if __name__ == "__main__":
    play_war()

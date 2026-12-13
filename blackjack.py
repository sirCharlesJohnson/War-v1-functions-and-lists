from doctest import testsource

from war_classes import Card, Deck


class Hand:
    def __init__(self) -> None:
        self.cards: list[Card] = []

    def add(self, card: Card) -> None:
        self.cards.append(card)

    def total(self) -> int:
        score = 0
        aces = 0
        for card in self.cards:
            if card.rank in ("Jack", "Queen", "King"):
                score += 10
            elif card.rank == "Ace":
                score += 11
                aces += 1
            else:
                score += int(card.rank)

        while score > 21 and aces > 0:
            score -= 10
            aces -= 1

        return score

    def __str__(self) -> str:
        return ", ".join(str(card) for card in self.cards)


if __name__ == "__main__":
    deck = Deck()
    # deck.shuffle()
    hand = Hand()
    hand.add(deck.deal())
    hand.add(deck.deal())

tests = [
    [Card("Ace", "♠"), Card("King", "♥")],  # 21
    [Card("Ace", "♠"), Card("Ace", "♥"), Card("9", "♦")],  # 21
    [Card("Ace", "♠"), Card("5", "♥"), Card("King", "♦")],  # 16
    [Card("Ace", "♠"), Card("Ace", "♥"), Card("Ace", "♦")],  # 13
]
for cards in tests:
    hand = Hand()
    for card in cards:
        hand.add(card)
    print(hand, "=", hand.total())

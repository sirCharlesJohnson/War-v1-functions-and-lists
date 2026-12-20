from war_classes import Card, Deck

TEST_DECK: list[Card] | None = None     # None = normal shuffled game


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

    def is_blackjack(self) -> bool:
        return len(self.cards) == 2 and self.total() == 21

    def __str__(self) -> str:
        return ", ".join(str(card) for card in self.cards)


def deal_opening_hands(deck: Deck, player: Hand, dealer: Hand) -> None:
    # Initial two-card deal
    for _ in range(2):
        player.add(deck.deal())
        dealer.add(deck.deal())


def settle_naturals(player: Hand, dealer: Hand) -> bool:
    # Determine the result
    if player.is_blackjack() or dealer.is_blackjack():
        print(f"\nDealer reveals: {dealer}")
        if player.is_blackjack() and dealer.is_blackjack():
            print("Both have Blackjack! Push (tie).")
        elif player.is_blackjack():
            print("Natural Blackjack! You win!")
        else:
            print("Dealer has Blackjack! Dealer wins!")
        return True  # a natural ended the hand
    return False  # no natural, sso the game carries on

def player_turn(deck: Deck, player: Hand, dealer: Hand) -> None:
    # Player turn: Hit or Stand
    while player.total() < 21:
        choice = input("Do you want to (H)it or (S)tand? ").strip().lower()

        if choice in ("h", "hit"):
            card = deck.deal()
            player.add(card)
            print(f"You drew {card} -> Hand: {player}")
        elif choice in ("s", "stand"):
            break
        else:
            print("Please enter either 'h', 'hit' or 'stand'.")



def dealer_turn(deck: Deck, dealer: Hand) -> None:
    # Dealers turn
    print("\nDealer's turn...")
    print(f"Dealer reveals: {dealer} (Total: {dealer.total()})")

    while dealer.total() < 17:
        card = deck.deal()
        dealer.add(card)
        print(f"Dealer draws {card} -> {dealer} (Total: {dealer.total()})")



def settle_hand(player: Hand, dealer: Hand) -> None:
    player_total = player.total()
    dealer_total = dealer.total()

    print(f"\nFinal Totals - You: {player_total} | Dealer: {dealer_total}")

    if dealer_total > 21:
        print("Dealer busts! You win!")
    elif player_total > dealer_total:
        print("You win!")
    elif dealer_total > player_total:
        print("Dealer wins!")
    else:
        print("It's a tie!")



def play_blackjack() -> None:
    deck = Deck()
    deck.shuffle()
    if TEST_DECK:
        deck.cards = list(TEST_DECK)
    player = Hand()
    dealer = Hand()

    deal_opening_hands(deck, player, dealer)
    print(f"Your hand: {player} = {player.total()}")
    print(f"Dealer shows: {dealer.cards[0]}")
    if settle_naturals(player, dealer):
        return

    player_turn(deck, player, dealer)
    if player.total() > 21:
        print("Bust! You went over 21!")
        return

    dealer_turn(deck, dealer)
    settle_hand(player, dealer)


def run_test() -> None:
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


def ask_yes_no(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False
        print("Please enter either 'y' or 'n'.")


def main() -> None:
    while True:
        play_blackjack()
        if not ask_yes_no("\nDo you want to play again? (y/n): "):
            print("Thank you for playing!")
            break


if __name__ == "__main__":
    main()

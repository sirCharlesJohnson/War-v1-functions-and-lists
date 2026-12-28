from enum import Enum
from war_classes import Card, Deck
from dataclasses import dataclass


# TEST_DECK = [Card("10", "♠"), Card("7", "♦"), Card("6", "♥"), Card("10", "♣"), Card("5", "♠")]
TEST_DECK: list[Card] | None = None  # None = normal shuffled game
STARTING_CHIPS = 100


class Outcome(Enum):
    BLACKJACK = "blackjack"
    WIN = "win"
    LOSE = "lose"
    PUSH = "push"


@dataclass
class HandResult:
    outcome: Outcome
    bet: int  # the FINAL bet: doubled if the player doubled down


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

    print(f"\nYour hand: {player} (Total: {player.total()})")
    print(f"Dealer shows: {dealer.cards[0]}")


def settle_naturals(player: Hand, dealer: Hand) -> Outcome | None:
    # Determine the result
    if not (player.is_blackjack() or dealer.is_blackjack()):
        return None
    print(f"\nDealer reveals: {dealer} (Total: {dealer.total()})")
    if player.is_blackjack() and dealer.is_blackjack():
        print("Both have Blackjack! Push (tie).")
        return Outcome.PUSH
    elif player.is_blackjack():
        print("Natural Blackjack! You win!")
        return Outcome.BLACKJACK
    else:
        print("Dealer has Blackjack! Dealer wins!")
        return Outcome.LOSE


def player_turn(deck: Deck, player: Hand, can_double: bool) -> bool:
    """Returns True if the player doubled down, False otherwise."""
    while player.total() < 21:
        # offer Double Down only on the opening 2 cards when chips allow
        offer_double = can_double and len(player.cards) == 2

        if offer_double:
            choice = input("Do you want to Hit, Stand, or Double down (h/s/d)? ").strip().lower()
        else:
            choice = input("Do you want to Hit or Stand (h/s)? ").strip().lower()

        if choice in ("h", "hit"):
            card = deck.deal()
            player.add(card)
            print(f"You drew {card} -> Hand: {player} (Total: {player.total()})")
        elif choice in ("s", "stand"):
            return False
        elif offer_double and choice in ("d", "double", "double down"):
            card = deck.deal()
            player.add(card)
            print(f"Double down! You drew {card} -> Hand: {player} (Total: {player.total()})")
            return True
        else:
            if offer_double:
                print("Please enter 'h', 's', or 'd'.")
            else:
                print("Please enter either 'h', 'hit' or 'stand'.")

    return False


def dealer_turn(deck: Deck, dealer: Hand) -> None:
    # Dealers turn
    print("\nDealer's turn...")
    print(f"Dealer reveals: {dealer} (Total: {dealer.total()})")

    while dealer.total() < 17:
        card = deck.deal()
        dealer.add(card)
        print(f"Dealer draws {card} -> {dealer} (Total: {dealer.total()})")


def settle_hand(player: Hand, dealer: Hand) -> Outcome:
    player_total = player.total()
    dealer_total = dealer.total()

    print(f"\nFinal Totals - You: {player_total} | Dealer: {dealer_total}")

    if dealer_total > 21:
        print("Dealer busts! You win!")
        return Outcome.WIN
    elif player_total > dealer_total:
        print("You win!")
        return Outcome.WIN
    elif dealer_total > player_total:
        print("Dealer wins!")
        return Outcome.LOSE
    else:
        print("It's a tie!")
        return Outcome.PUSH


def play_blackjack(chips: int, bet: int) -> HandResult:
    deck = Deck()
    deck.shuffle()
    if TEST_DECK:
        deck.cards.extend(TEST_DECK)
    player = Hand()
    dealer = Hand()

    deal_opening_hands(deck, player, dealer)
    natural_outcome = settle_naturals(player, dealer)
    if natural_outcome is not None:
        return HandResult(natural_outcome, bet)

    can_double = chips >= bet * 2
    if player_turn(deck, player, can_double):
        bet *= 2

    if player.total() > 21:
        print("Bust! You went over 21!")
        return HandResult(Outcome.LOSE, bet)

    dealer_turn(deck, dealer)
    return HandResult(settle_hand(player, dealer), bet)


def ask_bet(chips: int) -> int:
    bet = 0
    while not (1 <= bet <= chips):
        raw = input(f"What do you want to bet (1-{chips} chips)? ").strip()
        try:
            bet = int(raw)
        except ValueError:
            print("Please enter a number.")
            continue

        if not (1 <= bet <= chips):
            print(f"Bets must be between 1 and {chips}.")
    return bet


def apply_result(chips: int, bet: int, outcome: Outcome) -> int:
    if outcome == Outcome.BLACKJACK:
        payout = bet * 3 // 2
        print(f"Blackjack pays 3:2! (+{payout} chips)")
        return chips + payout
    elif outcome == Outcome.WIN:
        print(f"You won {bet} chips!")
        return chips + bet
    elif outcome == Outcome.LOSE:
        print(f"You lost {bet} chips.")
        return chips - bet
    elif outcome == Outcome.PUSH:
        print("Push! Your bet is returned.")
        return chips
    else:
        raise ValueError(f"Unknown outcome: {outcome}")


def play_session() -> int:
    chips = STARTING_CHIPS
    while chips > 0:
        print(f"\nChips: {chips}")
        bet = ask_bet(chips)
        result = play_blackjack(chips, bet)
        chips = apply_result(chips, result.bet, result.outcome)
        print(f"Chips: {chips}")
        if chips <= 0:
            print("You're out of chips. Game over!")
            break
        if not ask_yes_no("\nPlay another hand? (y/n): "):
            print(f"You cash out with {chips} chips.")
            break
    return chips


def main() -> None:
    while True:
        chips = play_session()
        if chips == 0:
            if not ask_yes_no("\nStart over with fresh chips? (y/n): "):
                print("Thank you for playing!")
                break
        else:
            print("Thank you for playing!")
            break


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


if __name__ == "__main__":
    main()

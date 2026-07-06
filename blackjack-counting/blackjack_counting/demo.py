"""Non-interactive demo of Hi-Lo counting."""

from __future__ import annotations

from .counter import CardCounter


def main() -> None:
    counter = CardCounter(decks_in_shoe=6)

    sample_hands = [
        ["10", "6", "5"],
        ["2", "3", "4", "A"],
        ["K", "Q", "7"],
        ["8", "9", "2", "2", "2"],
    ]

    print("Blackjack Counting — Hi-Lo demo (6-deck shoe)\n")

    for index, hand in enumerate(sample_hands, start=1):
        counter.see_cards(hand)
        snap = counter.snapshot()
        print(f"Hand {index}: {', '.join(hand)}")
        print(
            f"  running={snap['running_count']:+d}  "
            f"true={snap['true_count']:+.2f}  "
            f"decks_left={snap['decks_remaining']:.2f}"
        )

    print("\nDone. Positive true count favors the player; negative favors the house.")


if __name__ == "__main__":
    main()

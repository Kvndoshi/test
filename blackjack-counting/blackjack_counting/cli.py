"""Interactive CLI for dealing cards and tracking count."""

from __future__ import annotations

import sys

from .counter import RANKS, CardCounter


def print_status(counter: CardCounter) -> None:
    snap = counter.snapshot()
    print(
        f"Running: {snap['running_count']:+d} | "
        f"True: {snap['true_count']:+.2f} | "
        f"Cards seen: {snap['cards_seen']} | "
        f"Decks left: {snap['decks_remaining']:.2f}"
    )


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    decks = float(argv[0]) if argv else 6.0
    counter = CardCounter(decks_in_shoe=decks)

    print("Blackjack Counting CLI (Hi-Lo)")
    print(f"Shoe size: {decks:g} deck(s)")
    print(f"Enter ranks ({', '.join(RANKS)}), space-separated. Commands: reset, quit\n")

    while True:
        try:
            line = input("cards> ").strip()
        except EOFError:
            print()
            break

        if not line:
            continue
        if line.lower() in {"q", "quit", "exit"}:
            break
        if line.lower() == "reset":
            counter.reset()
            print("Counter reset.")
            print_status(counter)
            continue

        try:
            ranks = line.replace(",", " ").split()
            counter.see_cards(ranks)
        except ValueError as exc:
            print(f"Error: {exc}")
            continue

        print_status(counter)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

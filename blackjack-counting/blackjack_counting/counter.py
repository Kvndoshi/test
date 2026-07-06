"""Hi-Lo card counting implementation."""

from __future__ import annotations

from dataclasses import dataclass

RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")


def hi_lo_value(rank: str) -> int:
    """Return the Hi-Lo count adjustment for a card rank."""
    normalized = rank.upper()
    if normalized in {"10", "J", "Q", "K", "A"}:
        return -1
    if normalized in {"2", "3", "4", "5", "6"}:
        return 1
    if normalized in {"7", "8", "9"}:
        return 0
    raise ValueError(f"Unknown card rank: {rank!r}")


@dataclass
class CardCounter:
    """Tracks running and true count for a shoe."""

    decks_in_shoe: float = 6.0

    def __post_init__(self) -> None:
        if self.decks_in_shoe <= 0:
            raise ValueError("decks_in_shoe must be positive")
        self.running_count = 0
        self.cards_seen = 0

    @property
    def cards_per_deck(self) -> int:
        return 52

    @property
    def total_cards(self) -> int:
        return int(self.decks_in_shoe * self.cards_per_deck)

    @property
    def cards_remaining(self) -> int:
        return max(self.total_cards - self.cards_seen, 0)

    @property
    def decks_remaining(self) -> float:
        if self.cards_remaining == 0:
            return 0.0
        return self.cards_remaining / self.cards_per_deck

    @property
    def true_count(self) -> float:
        decks = self.decks_remaining
        if decks <= 0:
            return 0.0
        return self.running_count / decks

    def see_card(self, rank: str) -> None:
        """Record a dealt card and update the running count."""
        self.running_count += hi_lo_value(rank)
        self.cards_seen += 1

    def see_cards(self, ranks: list[str]) -> None:
        for rank in ranks:
            self.see_card(rank)

    def reset(self) -> None:
        self.running_count = 0
        self.cards_seen = 0

    def snapshot(self) -> dict[str, float | int]:
        return {
            "running_count": self.running_count,
            "true_count": round(self.true_count, 2),
            "cards_seen": self.cards_seen,
            "cards_remaining": self.cards_remaining,
            "decks_remaining": round(self.decks_remaining, 2),
        }

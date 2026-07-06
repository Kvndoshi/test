import unittest

from blackjack_counting.counter import CardCounter, hi_lo_value


class TestHiLoValue(unittest.TestCase):
    def test_low_cards_positive(self) -> None:
        for rank in ("2", "3", "4", "5", "6"):
            self.assertEqual(hi_lo_value(rank), 1)

    def test_neutral_cards_zero(self) -> None:
        for rank in ("7", "8", "9"):
            self.assertEqual(hi_lo_value(rank), 0)

    def test_high_cards_negative(self) -> None:
        for rank in ("10", "J", "Q", "K", "A"):
            self.assertEqual(hi_lo_value(rank), -1)


class TestCardCounter(unittest.TestCase):
    def test_running_count_after_known_sequence(self) -> None:
        counter = CardCounter(decks_in_shoe=1)
        counter.see_cards(["2", "3", "10", "A"])
        self.assertEqual(counter.running_count, 0)

    def test_true_count_scales_with_decks_remaining(self) -> None:
        counter = CardCounter(decks_in_shoe=2)
        counter.see_cards(["2", "2", "2", "2"])
        self.assertEqual(counter.running_count, 4)
        self.assertAlmostEqual(counter.true_count, 4 / (104 - 4) * 52)

    def test_reset_clears_state(self) -> None:
        counter = CardCounter()
        counter.see_card("5")
        counter.reset()
        self.assertEqual(counter.running_count, 0)
        self.assertEqual(counter.cards_seen, 0)


if __name__ == "__main__":
    unittest.main()

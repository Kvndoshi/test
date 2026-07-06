# Blackjack Counting

A small Python project that demonstrates the **Hi-Lo** card counting system used in blackjack.

## What it does

- Tracks a **running count** as cards are dealt
- Computes **true count** (running count ÷ decks remaining)
- Includes a CLI demo and unit tests

## Requirements

- Python 3.10+

## Setup

No third-party dependencies are required.

```bash
cd blackjack-counting
python -m unittest discover -s tests -v
```

## Run the demo

```bash
python -m blackjack_counting.demo
```

Deal sample hands interactively:

```bash
python -m blackjack_counting.cli
```

## Hi-Lo values

| Cards | Count change |
|-------|--------------|
| 2–6   | +1           |
| 7–9   | 0            |
| 10–A  | -1           |

True count = running count ÷ estimated decks remaining.

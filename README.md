# Deck Of Cards

[![Tests](https://github.com/Abdirahmanjabdi/deck-of-cards/actions/workflows/tests.yml/badge.svg)](https://github.com/Abdirahmanjabdi/deck-of-cards/actions/workflows/tests.yml)

A small Python SDK for the [Deck of Cards API](https://deckofcardsapi.com/), and a game that uses it.

The game draws a shuffled deck one card at a time and discards each card face down. A King starts a new pile and is its first card. Every move is logged, and the game ends with a report of the top card, bottom card and size of each pile.

## Run it

Needs Python 3.10 or newer.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m game.main
```

Options: `--decks 2` and `--log-file my.log`. The log is also saved to `game.log`.

Run the tests (no internet needed): `pytest`

## How it's organised

| Part | Job |
|---|---|
| `deck_sdk/` | Talks to the API. Knows nothing about the game. |
| `game/rules.py` | Decides which cards start a new pile. |
| `game/engine.py` | Plays the game and keeps the piles. |
| `game/main.py` | Command line, logging and the printed report. |

## Decisions

- **First card is a King:** it starts pile 1, so there is never an empty pile.
- **Face down:** cards are logged by code so every move can be traced. In the API, `0` means 10, so `0H` is the 10 of Hearts.
- **Pile order:** I checked that the API lists a pile from bottom to top.
- **Errors:** the API can return status 200 with `"success": false`, so the SDK checks both and raises `DeckAPIError`.
- **Retries:** when the connection fails, or when the API says it's busy and gives a time to retry. Never when an answer is lost, because repeating a draw could lose a card.
- **Who keeps the piles:** the game does, then compares them with the API at the end.

## Known limitation

With more than one deck, the API reports success but doesn't add some duplicate cards to piles. The game's report is still correct, and it logs a `MISMATCH` warning for each affected pile.

## With more time

- JSON logs, so they can be searched in a tool like CloudWatch or Grafana
- A Docker image

AI use is recorded in [PROMPTS.md](PROMPTS.md).
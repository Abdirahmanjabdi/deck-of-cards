# AI usage

I used Claude throughout this project. This file records the main prompts, what came out of them and the decisions that followed. Prompts are edited for clarity and length.

**Approach:** I built the SDK step by step with Claude as a tutor and reviewer. Claude then generated the game, tests and CI workflow, which I integrated through feature branches.

## 1. Understanding the brief

**Prompt:** Break down the brief so I understand the whole task and what is expected.

**Outcome:** Split the work into two parts: an SDK that only talks to the API, and a game that only knows the rules.

## 2. Card model

**Prompt:** Guide me step by step through modelling a card.

**Outcome:** I wrote `Card` as a frozen dataclass and confirmed that a card can't be changed once created.

## 3. Deck client

**Prompt:** Review my client methods, and show me the correct way to send cards to a pile and read its size.

**Outcome:** Cards are sent by their short code (`KH`), which is how the API identifies them. I also tested the pile order: the API lists cards from bottom to top.

## 4. Error handling

**Prompt:** Give me an exception class and a shared request helper for my client, then review my refactor.

**Outcome:** Drawing from an empty deck returns status 200 with `"success": false`, so checking the status code isn't enough. The helper checks both and raises one clear error, `DeckAPIError`.

## 5. Game, logging, tests and CI

**Prompt:** Write the remaining code and explain it, while I direct the work at a high level.

**Outcome:** Claude generated the game, report, offline tests, GitHub Actions workflow and README.

**Issue found:** the first version read the piles back from the API and failed with two decks, because the API reported success without adding some duplicate cards.

**Decision:** the game keeps its own piles and compares them with the API at the end.

## 6. Final review

**Prompt:** Check the finished repo against the brief.

**Outcome:** Confirmed the requirements were met, and expanded this file.
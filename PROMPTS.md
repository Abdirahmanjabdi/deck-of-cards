## 1. Card model 
Prompt: Asked claude to guide me on step one building out the modelling of the card.
What I got: An explanation and example of book class to understand and use
What I did: Read it and understood the logic and converted it to the card class i needed and tested out the frozen=True block changes.

## 2. add_to_pile
Prompt: I joined card.value + card.suit and asked Claude for the correct way.
What I got: use card.code, and how to read the pile count from the response.
What I learned: the API identifies cards by short codes like KH, not full names.

## 3. error handeling
Prompt: I asked for the helper and got the code 
what i got: the code and an explanation
what i did: implemented it  

## 4. Game, logging, report, tests and CI
Prompt: I had built the SDK step by step, then asked Claude to write the remaining code and explain it, so I could focus on the design and on understanding it.
What I got: the game, the tests, the GitHub Actions workflow and a README draft.
What went wrong: the first version read the piles back from the API and crashed with two decks. The API was returning success without adding the card.
What changed: the game now keeps its own piles and checks them against the API at the end.
What I did: i essentially built out the new files added the code templaes and verified they work and function as they should while gaining a deeper understanding.
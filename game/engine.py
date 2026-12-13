import logging
from dataclasses import dataclass

from deck_sdk.client import DeckClient
from deck_sdk.models import Card

from .rules import starts_new_pile

logger = logging.getLogger(__name__)

CARDS_PER_DECK = 52


@dataclass(frozen=True)
class PileSummary:
    name: str
    top: Card
    bottom: Card
    count: int


class Game:
    def __init__(self, client: DeckClient, deck_count: int = 1):
        self.client = client
        self.deck_count = deck_count
        self.deck_id = ""
        # Each pile is a list of cards, bottom first and top last.
        self.piles: list[list[Card]] = []

    def play(self) -> list[PileSummary]:
        self.deck_id = self.client.new_shuffled_deck(self.deck_count)
        logger.info("NEW DECK  id=%s decks=%d", self.deck_id, self.deck_count)

        for number in range(1, CARDS_PER_DECK * self.deck_count + 1):
            card = self.client.draw(self.deck_id)[0]
            logger.info("DRAW      #%d %s", number, card.code)
            self._discard(card)

        logger.info("GAME OVER piles=%d", len(self.piles))
        self._check_against_api()
        return self._summarise()

    def _discard(self, card: Card) -> None:
        # The first card always needs a pile, so a first-card King
        # starts pile_1 instead of leaving an empty pile behind.
        if not self.piles or starts_new_pile(card):
            self.piles.append([])
            logger.info("NEW PILE  pile_%d", len(self.piles))

        pile = self.piles[-1]
        name = f"pile_{len(self.piles)}"
        self.client.add_to_pile(self.deck_id, name, [card])
        pile.append(card)
        logger.info("DISCARD   %s face down on %s (size=%d)", card.code, name, len(pile))

    def _check_against_api(self) -> None:
        """Warn if the API's piles don't match the ones we kept."""
        for number, pile in enumerate(self.piles, start=1):
            name = f"pile_{number}"
            if self.client.list_pile(self.deck_id, name) != pile:
                logger.warning("MISMATCH  %s differs from the API's copy", name)

    def _summarise(self) -> list[PileSummary]:
        return [
            PileSummary(f"pile_{number}", top=pile[-1], bottom=pile[0], count=len(pile))
            for number, pile in enumerate(self.piles, start=1)
        ]

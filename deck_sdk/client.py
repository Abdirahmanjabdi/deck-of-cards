import requests

from .models import Card


class DeckClient:
    def __init__(
        self,
        base_url: str = "https://deckofcardsapi.com/api/deck",
        timeout: float = 10,
    ):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()

    def new_shuffled_deck(self) -> str:
        response = self.session.get(
            f"{self.base_url}/new/shuffle/?deck_count=1",
            timeout=self.timeout,
        )
        response.raise_for_status()
        data = response.json()
        return data["deck_id"]

    def draw(self, deck_id: str, count: int = 1) -> list[Card]:
        response = self.session.get(
            f"{self.base_url}/{deck_id}/draw/",
            params={"count": count},
            timeout=self.timeout,
        )
        response.raise_for_status()
        data = response.json()
        return [Card.from_api(card) for card in data["cards"]]
    
    def add_to_pile(self, deck_id: str, pile: str, cards: list[Card]) -> int:
        response = self.session.get(
            f"{self.base_url}/{deck_id}/pile/{pile}/add/",
            params={"cards": ",".join(card.code for card in cards)},
            timeout=self.timeout,
        )
        response.raise_for_status()
        data = response.json()
        return data["piles"][pile]["remaining"]

    def list_pile(self, deck_id: str, pile: str) -> list[Card]:
        response = self.session.get(
            f"{self.base_url}/{deck_id}/pile/{pile}/list/",
            timeout=self.timeout,
        )
        response.raise_for_status()
        data = response.json()
        return [Card.from_api(card) for card in data["piles"][pile]["cards"]]
        print([card.code for card in c.list_pile(d, 'pile1')])
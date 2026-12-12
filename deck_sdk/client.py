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
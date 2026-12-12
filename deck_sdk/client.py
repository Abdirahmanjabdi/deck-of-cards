import requests
from .exceptions import DeckAPIError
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

    def _get(self, path: str, params: dict | None = None) -> dict:
            try:
                response = self.session.get(
                    f"{self.base_url}{path}", params=params, timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
            except requests.RequestException as exc:
                raise DeckAPIError(f"Request to {path} failed: {exc}") from exc
    
            if not data.get("success"):
                raise DeckAPIError(data.get("error", "Unknown API error"))
            return data
        

    def new_shuffled_deck(self) -> str:
        data = self._get("/new/shuffle/", params={"deck_count": 1})
        return data["deck_id"]

    def draw(self, deck_id: str, count: int = 1) -> list[Card]:
        data = self._get(f"/{deck_id}/draw/", params={"count": count})
        return [Card.from_api(card) for card in data["cards"]]
    
    def add_to_pile(self, deck_id: str, pile: str, cards: list[Card]) -> int:
        data = self._get(
            f"/{deck_id}/pile/{pile}/add/",
            params={"cards": ",".join(card.code for card in cards)},
        )
        return data["piles"][pile]["remaining"]

    def list_pile(self, deck_id: str, pile: str) -> list[Card]:
        data = self._get(f"/{deck_id}/pile/{pile}/list/")
        return [Card.from_api(card) for card in data["piles"][pile]["cards"]]
       
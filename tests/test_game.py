from deck_sdk.models import Card
from game import engine
from game.engine import Game
from game.rules import starts_new_pile

VALUES = {"K": "KING", "Q": "QUEEN"}


def card(code: str) -> Card:
    return Card(code, VALUES.get(code[0], code[0]), "ANY")


class FakeClient:
    """Stands in for DeckClient, dealing a known list of cards offline."""

    def __init__(self, codes: list[str]):
        self.cards = [card(code) for code in codes]
        self.piles: dict[str, list[Card]] = {}

    def new_shuffled_deck(self, deck_count: int = 1) -> str:
        return "fake"

    def draw(self, deck_id: str, count: int = 1) -> list[Card]:
        return [self.cards.pop(0)]

    def add_to_pile(self, deck_id: str, pile: str, cards: list[Card]) -> int:
        self.piles.setdefault(pile, []).extend(cards)
        return len(self.piles[pile])

    def list_pile(self, deck_id: str, pile: str) -> list[Card]:
        return self.piles[pile]


def play(monkeypatch, codes: list[str]) -> list[tuple[str, str, int]]:
    """Play a short deck and return (bottom, top, count) for each pile."""
    monkeypatch.setattr(engine, "CARDS_PER_DECK", len(codes))
    summaries = Game(FakeClient(codes)).play()
    return [(pile.bottom.code, pile.top.code, pile.count) for pile in summaries]


def test_only_kings_start_a_new_pile():
    assert starts_new_pile(card("KH"))
    assert not starts_new_pile(card("QH"))


def test_king_is_first_card_of_the_new_pile(monkeypatch):
    piles = play(monkeypatch, ["2H", "3H", "KH", "4H"])
    assert piles == [("2H", "3H", 2), ("KH", "4H", 2)]


def test_first_card_king_leaves_no_empty_pile(monkeypatch):
    assert play(monkeypatch, ["KH", "2H"]) == [("KH", "2H", 2)]


def test_two_kings_in_a_row(monkeypatch):
    piles = play(monkeypatch, ["2H", "KH", "KS"])
    assert piles == [("2H", "2H", 1), ("KH", "KH", 1), ("KS", "KS", 1)]


def test_king_as_last_card(monkeypatch):
    assert play(monkeypatch, ["2H", "KH"]) == [("2H", "2H", 1), ("KH", "KH", 1)]


def test_warns_when_api_pile_does_not_match(monkeypatch, caplog):
    monkeypatch.setattr(FakeClient, "list_pile", lambda self, deck_id, pile: [])
    assert play(monkeypatch, ["2H", "3H"]) == [("2H", "3H", 2)]
    assert "MISMATCH" in caplog.text
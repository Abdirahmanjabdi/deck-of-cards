from unittest.mock import Mock

import pytest
import requests

from deck_sdk.client import DeckClient
from deck_sdk.exceptions import DeckAPIError
from deck_sdk.models import Card

KING = {"code": "KH", "value": "KING", "suit": "HEARTS", "image": "ignored"}


def client_returning(data: dict) -> DeckClient:
    """Build a client whose session returns this data instead of going online."""
    client = DeckClient()
    client.session = Mock()
    client.session.get.return_value.json.return_value = data
    return client


def test_draw_returns_cards():
    client = client_returning({"success": True, "cards": [KING]})
    assert client.draw("deck1") == [Card("KH", "KING", "HEARTS")]


def test_add_to_pile_sends_codes_and_returns_pile_size():
    client = client_returning(
        {"success": True, "remaining": 50, "piles": {"pile_1": {"remaining": 2}}}
    )
    cards = [Card("KH", "KING", "HEARTS"), Card("7S", "7", "SPADES")]

    assert client.add_to_pile("deck1", "pile_1", cards) == 2
    assert client.session.get.call_args.kwargs["params"] == {"cards": "KH,7S"}


def test_success_false_raises_even_with_status_200():
    client = client_returning({"success": False, "error": "Not enough cards"})
    with pytest.raises(DeckAPIError, match="Not enough cards"):
        client.draw("deck1")


def test_network_failure_raises_deck_api_error():
    client = DeckClient()
    client.session = Mock()
    client.session.get.side_effect = requests.Timeout("too slow")
    with pytest.raises(DeckAPIError, match="too slow"):
        client.new_shuffled_deck()
from deck_sdk.models import Card

NEW_PILE_VALUES = {"KING"}


def starts_new_pile(card: Card) -> bool:
    """Return True if this card should start a new discard pile."""
    return card.value in NEW_PILE_VALUES
from dataclasses import dataclass

@dataclass(frozen=True)
class Card:
    code: str
    value: str
    suit: str

    @classmethod
    def from_api(cls, data: dict) -> "Card":
        return cls(
            code=data["code"],
            value=data["value"],
            suit=data["suit"]
        )


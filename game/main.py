import argparse
import logging
import sys

from deck_sdk.client import DeckClient
from deck_sdk.exceptions import DeckAPIError

from .engine import Game, PileSummary

logger = logging.getLogger(__name__)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Play the King discard pile game.")
    parser.add_argument("--decks", type=int, default=1, help="number of decks to use")
    parser.add_argument("--log-file", default="game.log", help="where to save the log")
    return parser.parse_args()


def setup_logging(log_file: str) -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.StreamHandler(), logging.FileHandler(log_file, mode="w")],
    )


def print_report(summaries: list[PileSummary]) -> None:
    print(f"\n{'Pile':<10}{'Top':<8}{'Bottom':<8}{'Cards':>5}")
    for pile in summaries:
        print(f"{pile.name:<10}{pile.top.code:<8}{pile.bottom.code:<8}{pile.count:>5}")
    print(f"{'Total':<26}{sum(pile.count for pile in summaries):>5}")


def main() -> int:
    args = parse_args()
    setup_logging(args.log_file)
    try:
        summaries = Game(DeckClient(), deck_count=args.decks).play()
    except DeckAPIError as exc:
        logger.error("Game stopped: %s", exc)
        return 1
    print_report(summaries)
    return 0


if __name__ == "__main__":
    sys.exit(main())
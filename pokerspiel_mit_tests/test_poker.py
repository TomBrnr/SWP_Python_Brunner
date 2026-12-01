import pytest

from konstanten import Kombination, erstelle_symbole, anzahl_aller_haende
from poker_richtig import (
    karte_als_text,
    ist_flush,
    ist_strasse,
    ist_full_house,
    bestimme_kombination,
    berechne_differenz,
)


def test_karte_als_text() -> None:
    symbole: dict[int, str] = erstelle_symbole()
    assert karte_als_text((14, "♠"), symbole) == "A♠"
    assert karte_als_text((7, "♥"), symbole) == "7♥"


def test_ist_flush() -> None:
    assert ist_flush([(2, "♥"), (5, "♥"), (9, "♥"), (11, "♥"), (13, "♥")])
    assert not ist_flush([(2, "♥"), (5, "♥"), (9, "♦"), (11, "♥"), (13, "♥")])


def test_ist_strasse() -> None:
    assert ist_strasse([(5, "♥"), (6, "♦"), (7, "♣"), (8, "♠"), (9, "♥")])
    # Ass als 1: A-2-3-4-5
    assert ist_strasse([(14, "♥"), (2, "♦"), (3, "♣"), (4, "♠"), (5, "♥")])
    assert not ist_strasse([(5, "♥"), (6, "♦"), (7, "♣"), (8, "♠"), (10, "♥")])


def test_ist_full_house() -> None:
    assert ist_full_house([(3, "♥"), (3, "♦"), (3, "♣"), (9, "♠"), (9, "♥")])
    assert not ist_full_house([(3, "♥"), (3, "♦"), (3, "♣"), (9, "♠"), (10, "♥")])


def test_bestimme_kombination() -> None:
    royal: list[tuple[int, str]] = [(10, "♠"), (11, "♠"), (12, "♠"), (13, "♠"), (14, "♠")]
    zwei_paare: list[tuple[int, str]] = [(4, "♥"), (4, "♦"), (8, "♣"), (8, "♠"), (12, "♥")]
    nichts: list[tuple[int, str]] = [(2, "♥"), (6, "♦"), (9, "♣"), (11, "♠"), (13, "♥")]
    assert bestimme_kombination(royal) == Kombination.ROYAL_FLUSH
    assert bestimme_kombination(zwei_paare) == Kombination.ZWEI_PAARE
    assert bestimme_kombination(nichts) == Kombination.HOECHSTE_KARTE


def test_anzahl_aller_haende() -> None:
    assert anzahl_aller_haende() == 2_598_960




from enum import Enum


class Farbe(Enum):
    """Die vier Farben eines Pokerdecks."""

    HERZ = "♥"
    KARO = "♦"
    KREUZ = "♣"
    PIK = "♠"


class Rang(Enum):
    """Die 13 Ränge. Der Zahlenwert dient zum Sortieren und Vergleichen."""

    ZWEI = 2
    DREI = 3
    VIER = 4
    FUENF = 5
    SECHS = 6
    SIEBEN = 7
    ACHT = 8
    NEUN = 9
    ZEHN = 10
    BUBE = 11
    DAME = 12
    KOENIG = 13
    ASS = 14


class Kombination(Enum):
    """Pokerkombination: (Bezeichnung, exakte Anzahl möglicher Hände)."""

    ROYAL_FLUSH = ("Royal Flush", 4)
    STRAIGHT_FLUSH = ("Straight Flush", 36)
    POKER = ("Poker", 624)
    FULL_HOUSE = ("Full House", 3_744)
    FLUSH = ("Flush", 5_108)
    STRASSE = ("Straße", 10_200)
    DRILLING = ("Drilling", 54_912)
    ZWEI_PAARE = ("Zwei Paare", 123_552)
    PAAR = ("Paar", 1_098_240)
    HOECHSTE_KARTE = ("Höchste Karte", 1_302_540)

    @property
    def bezeichnung(self) -> str:
        return self.value[0]

    @property
    def anzahl(self) -> int:
        return self.value[1]


# Deck: jede Karte ist ein Tupel (Rang, Farbe)
def erstelle_deck() -> list[tuple[int, str]]:
    return [(rang.value, farbe.value) for farbe in Farbe for rang in Rang]


# Kurzzeichen der Bildkarten, z. B. {11: "B", 12: "D", 13: "K", 14: "A"}
def erstelle_symbole() -> dict[int, str]:
    return {rang.value: rang.name[0] for rang in Rang if rang.value > Rang.ZEHN.value}


# Anzahl aller möglichen Hände (Summe aller Kombinationen = 2.598.960)
def anzahl_aller_haende() -> int:
    return sum(kombination.anzahl for kombination in Kombination)

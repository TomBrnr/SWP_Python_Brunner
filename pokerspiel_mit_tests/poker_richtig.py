import random
from collections import Counter

from konstanten import Kombination, erstelle_deck, erstelle_symbole, anzahl_aller_haende

Karte = tuple[int, str]


# Karte als Text, z. B. (14, "♠") -> "A♠"
def karte_als_text(karte: Karte, symbole: dict[int, str]) -> str:
    rang, farbe = karte
    return symbole.get(rang, str(rang)) + farbe


# Ränge der Hand aufsteigend sortiert
def sortierte_raenge(hand: list[Karte]) -> list[int]:
    raenge: list[int] = []
    for rang, _ in hand:
        raenge.append(rang)
    return sorted(raenge)


# Wie oft jeder Rang vorkommt, z. B. [3, 2] bei einem Full House
def haeufigkeiten_der_raenge(hand: list[Karte]) -> list[int]:
    return sorted(Counter(sortierte_raenge(hand)).values(), reverse=True)


# Alle Karten haben dieselbe Farbe
def ist_flush(hand: list[Karte]) -> bool:
    return len({farbe for _, farbe in hand}) == 1


# Fünf Ränge hintereinander, auch A-2-3-4-5 (Ass zählt dann als 1)
def ist_strasse(hand: list[Karte]) -> bool:
    raenge = sortierte_raenge(hand)
    return len(set(raenge)) == len(hand) and (
        raenge[-1] - raenge[0] == len(hand) - 1 or raenge == [2, 3, 4, 5, 14]
    )


# Straße in einer Farbe
def ist_straight_flush(hand: list[Karte]) -> bool:
    return ist_strasse(hand) and ist_flush(hand)


# Straight Flush von 10 bis Ass (Royal Flush)
def ist_royal_flush(hand: list[Karte]) -> bool:
    return ist_straight_flush(hand) and sortierte_raenge(hand)[0] == 10


# Vier gleiche Ränge
def ist_poker(hand: list[Karte]) -> bool:
    return haeufigkeiten_der_raenge(hand)[0] == 4


# Drilling und Paar
def ist_full_house(hand: list[Karte]) -> bool:
    return haeufigkeiten_der_raenge(hand) == [3, 2]


# Drei gleiche Ränge
def ist_drilling(hand: list[Karte]) -> bool:
    return haeufigkeiten_der_raenge(hand)[0] == 3


# Zwei verschiedene Paare
def ist_zwei_paare(hand: list[Karte]) -> bool:
    return haeufigkeiten_der_raenge(hand) == [2, 2, 1]


# Zwei gleiche Ränge
def ist_paar(hand: list[Karte]) -> bool:
    return haeufigkeiten_der_raenge(hand)[0] == 2


# Gibt die beste Kombination der Hand zurück
def bestimme_kombination(hand: list[Karte]) -> Kombination:
    # Reihenfolge ist wichtig: von der besten zur schlechtesten Kombination
    if ist_royal_flush(hand):
        return Kombination.ROYAL_FLUSH
    if ist_straight_flush(hand):
        return Kombination.STRAIGHT_FLUSH
    if ist_poker(hand):
        return Kombination.POKER
    if ist_full_house(hand):
        return Kombination.FULL_HOUSE
    if ist_flush(hand):
        return Kombination.FLUSH
    if ist_strasse(hand):
        return Kombination.STRASSE
    if ist_drilling(hand):
        return Kombination.DRILLING
    if ist_zwei_paare(hand):
        return Kombination.ZWEI_PAARE
    if ist_paar(hand):
        return Kombination.PAAR
    return Kombination.HOECHSTE_KARTE


# Ganze Hand als Text, z. B. "A♠ 10♥ 3♦ ..."
def hand_als_text(hand: list[Karte], symbole: dict[int, str]) -> str:
    karten: str = ""
    for k in hand:
        karten = karten + karte_als_text(k, symbole) + " "
    return karten


# Simulation: viele Hände ziehen und Kombinationen zählen
def simuliere(deck: list[Karte], karten_pro_hand: int, spiele: int) -> Counter[Kombination]:
    zaehler: Counter[Kombination] = Counter()
    for _ in range(spiele):
        neue_hand: list[Karte] = random.sample(deck, karten_pro_hand)
        zaehler[bestimme_kombination(neue_hand)] += 1
    return zaehler


# Abweichung der Simulation von der Theorie in Prozentpunkten (+ = öfter als erwartet)
def berechne_differenz(simuliert: float, theoretisch: float) -> float:
    return simuliert - theoretisch


# Ausgabe: Simulation und Theorie in Prozent vergleichen (2 Nachkommastellen)
def zeige_ergebnis(zaehler: Counter[Kombination], spiele: int, gesamt: int) -> None:
    # Ternary Operator mit Tupel: (Wert_wenn_False, Wert_wenn_True)[Bedingung]
    wort: str = ("Spielen", "Spiel")[spiele == 1]
    print(f"Ergebnis nach {spiele} {wort}")
    print(f"{'Kombination':<15}{'Anzahl':>10}{'Simuliert':>11}{'Theorie':>10}{'Differenz':>11}")
    for kombination in Kombination:
        simuliert: float = zaehler[kombination] / spiele * 100
        theoretisch: float = kombination.anzahl / gesamt * 100
        differenz: float = berechne_differenz(simuliert, theoretisch)
        print(f"{kombination.bezeichnung:<15}{zaehler[kombination]:>10}{simuliert:>10.2f}%{theoretisch:>9.2f}%{differenz:>+10.2f}%")


def main() -> None:
    karten_pro_hand: int = 5
    standard_spiele: int = 100_000
    deck: list[Karte] = erstelle_deck()
    symbole: dict[int, str] = erstelle_symbole()

    try:
        eingabe: str = input(f"Wie viele Spiele simulieren? (Enter = {standard_spiele}): ").strip()
        # Ternary Operator mit Tupel: leere Eingabe -> Standardwert
        spiele: int = int((eingabe, str(standard_spiele))[eingabe == ""])
        if spiele <= 0:
            raise ValueError("Die Anzahl muss größer als 0 sein.")

        # Beispielhand: zufällige Karten ziehen und anzeigen
        hand: list[Karte] = random.sample(deck, karten_pro_hand)
        print("Beispielhand:", hand_als_text(hand, symbole))
        print("Kombination:", bestimme_kombination(hand).bezeichnung)
        print()

        zaehler: Counter[Kombination] = simuliere(deck, karten_pro_hand, spiele)
        zeige_ergebnis(zaehler, spiele, anzahl_aller_haende())
    except ValueError as fehler:
        print(f"Ungültige Eingabe: {fehler}")
    except KeyboardInterrupt:
        print("\nProgramm abgebrochen.")


if __name__ == "__main__":
    main()
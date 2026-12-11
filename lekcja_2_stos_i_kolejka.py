"""Lekcja 2. Sprawdzanie poprawności nawiasów za pomocą stosu.

Uzupełnij poprawne_nawiasy(tekst). Uwzględnij (), [] i {}.
Pomiń znaki, które nie są nawiasami. Zwróć True albo False.

Zadanie dodatkowe: użyj collections.deque do symulacji zdarzeń
„wpływa A”, „wpływa B”, „obsługa”, „wpływa C”, „obsługa”.
Zapisz w komentarzu kolejność obsługi i stan końcowy kolejki.

Sprawdzanie: python lekcja_2_stos_i_kolejka.py
"""

import unittest
from collections import deque


def poprawne_nawiasy(tekst):
    stos = []
    pary = {")": "(", "]": "[", "}": "{"}

    for znak in tekst:
        if znak in ("(", "[", "{"):
            stos.append(znak)
        elif znak in pary:
            if not stos or stos[-1] != pary[znak]:
                return False
            stos.pop()

    return not stos


def symuluj_kolejke():
    kolejka = deque()
    kolejka.append("A")
    kolejka.append("B")
    obsluzeni = [kolejka.popleft()]
    kolejka.append("C")
    obsluzeni.append(kolejka.popleft())
    obsluzeni.append(kolejka.popleft())

    # Kolejność obsługi: A, B, C. Stan końcowy kolejki: [].
    return obsluzeni, list(kolejka)


class TestNawiasow(unittest.TestCase):
    def test_poprawne(self):
        for tekst in ("([]){}", "", "a(b[c])"):
            with self.subTest(tekst=tekst):
                self.assertIs(poprawne_nawiasy(tekst), True)

    def test_niepoprawne(self):
        for tekst in ("([)]", "]", "(("):
            with self.subTest(tekst=tekst):
                self.assertIs(poprawne_nawiasy(tekst), False)


if __name__ == "__main__":
    unittest.main()

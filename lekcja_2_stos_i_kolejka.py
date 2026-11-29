"""Lekcja 2. Sprawdzanie poprawności nawiasów za pomocą stosu.

Uzupełnij poprawne_nawiasy(tekst). Uwzględnij (), [] i {}.
Pomiń znaki, które nie są nawiasami. Zwróć True albo False.

Zadanie dodatkowe: użyj collections.deque do symulacji zdarzeń
„wpływa A”, „wpływa B”, „obsługa”, „wpływa C”, „obsługa”.
Zapisz w komentarzu kolejność obsługi i stan końcowy kolejki.

Sprawdzanie: python lekcja_2_stos_i_kolejka.py
"""

import unittest


def poprawne_nawiasy(tekst):
    raise NotImplementedError("Uzupełnij funkcję poprawne_nawiasy.")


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

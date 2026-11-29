"""Praca domowa po bloku 2.

1. OrderFlow. Posortuj wszystkie rekordy z próbki według daty utworzenia
   rosnąco, a przy remisie według ID rosnąco. Daty są zapisane w formacie
   RRRR-MM-DD. Użyj własnego sortowania przez wstawianie. Zwróć
   (posortowana_kopia, liczba_porownan), licząc tak jak na lekcji 2.
   Porównaj ten sam zestaw w porządku rosnącym i odwróconym.
   W komentarzu zapisz liczbę porównań dla obu wejść.

2. Programowanie dynamiczne. Można pokonać 1 lub 2 stopnie na krok.
   Uzupełnij sposoby(n) dla całkowitego n >= 0. Zapisuj wyniki
   rekurencji w słowniku należącym do jednego wywołania funkcji.
   Dla 0 stopni istnieje jeden sposób, czyli brak kroków.
   Na kartce rozpisz drzewo wywołań prostej rekurencji dla n = 5
   i zaznacz powtarzające się podproblemy.

Sprawdzanie: python praca_domowa.py
"""

import unittest


ZAMOWIENIA = [
    {"id": "ORD-0003", "data_utworzenia": "2026-11-20", "status": "PAID"},
    {"id": "ORD-0002", "data_utworzenia": "2026-11-18", "status": "NEW"},
    {"id": "ORD-0004", "data_utworzenia": "2026-11-18", "status": "PAID"},
    {"id": "ORD-0001", "data_utworzenia": "2026-11-21", "status": "CANCELLED"},
]


def sortuj_zamowienia(zamowienia):
    raise NotImplementedError("Uzupełnij sortowanie zamówień.")


def sposoby(n):
    pamiec = {0: 1, 1: 1}

    def policz(k):
        raise NotImplementedError("Wykorzystaj pamięć podproblemów.")

    return policz(n)


class TestZamowien(unittest.TestCase):
    def test_daty_i_remis(self):
        dane = ZAMOWIENIA.copy()
        wynik, _ = sortuj_zamowienia(dane)
        self.assertEqual(
            [rekord["id"] for rekord in wynik],
            ["ORD-0002", "ORD-0004", "ORD-0003", "ORD-0001"],
        )
        self.assertEqual(dane, ZAMOWIENIA)
        self.assertIsNot(wynik, dane)

    def test_porownania(self):
        dane = [ZAMOWIENIA[i] for i in (1, 2, 0, 3)]
        self.assertEqual(sortuj_zamowienia(dane), (dane, 3))
        self.assertEqual(sortuj_zamowienia(dane[::-1]), (dane, 6))

    def test_puste_dane(self):
        self.assertEqual(sortuj_zamowienia([]), ([], 0))


class TestSchodow(unittest.TestCase):
    def test_przypadki_bazowe(self):
        self.assertEqual(sposoby(0), 1)
        self.assertEqual(sposoby(1), 1)

    def test_wieksze_wartosci(self):
        self.assertEqual(sposoby(2), 2)
        self.assertEqual(sposoby(5), 8)
        self.assertEqual(sposoby(35), 14_930_352)


if __name__ == "__main__":
    unittest.main()

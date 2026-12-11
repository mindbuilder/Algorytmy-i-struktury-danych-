"""Lekcja 1. Wyszukiwanie liniowe i binarne.

Uzupełnij szukaj_binarnie(dane, cel). Dane są posortowane rosnąco.
Zwróć parę (indeks, liczba_sprawdzen). Indeks to None, gdy celu
nie ma. Przy duplikatach wystarczy dowolny indeks z poprawną wartością.
Jedno sprawdzenie oznacza zajrzenie do jednej pozycji listy.

Porównaj oba podejścia dla początku, środka, końca i braku wartości
na liście list(range(0, 64, 2)). Zapisz, kiedy wyszukiwanie liniowe
potrzebuje mniej sprawdzeń i kiedy opłaca się uporządkować dane.

Sprawdzanie: python lekcja_1_wyszukiwanie.py
"""

import unittest


def szukaj_liniowo(dane, cel):
    for indeks, wartosc in enumerate(dane):
        if wartosc == cel:
            return indeks, indeks + 1
    return None, len(dane)


def szukaj_binarnie(dane, cel):
    lewy = 0
    prawy = len(dane) - 1
    sprawdzenia = 0

    while lewy <= prawy:
        srodek = (lewy + prawy) // 2
        sprawdzenia += 1

        if dane[srodek] == cel:
            return srodek, sprawdzenia
        if dane[srodek] < cel:
            lewy = srodek + 1
        else:
            prawy = srodek - 1

    return None, sprawdzenia


class TestWyszukiwania(unittest.TestCase):
    def test_srodek(self):
        self.assertEqual(szukaj_binarnie([2, 4, 6, 8, 10], 6), (2, 1))

    def test_poczatek_i_koniec(self):
        dane = [2, 4, 6, 8, 10]
        for cel, indeks in ((2, 0), (10, 4)):
            with self.subTest(cel=cel):
                wynik, sprawdzenia = szukaj_binarnie(dane, cel)
                self.assertEqual(wynik, indeks)
                self.assertIn(sprawdzenia, range(1, 4))

    def test_brak_elementu(self):
        indeks, sprawdzenia = szukaj_binarnie([2, 4, 6, 8, 10], 7)
        self.assertIsNone(indeks)
        self.assertIn(sprawdzenia, range(1, 4))

    def test_duplikaty(self):
        dane = [2, 4, 4, 4, 8]
        indeks, _ = szukaj_binarnie(dane, 4)
        self.assertIn(indeks, (1, 2, 3))

    def test_puste_dane(self):
        self.assertEqual(szukaj_binarnie([], 5), (None, 0))


if __name__ == "__main__":
    unittest.main()

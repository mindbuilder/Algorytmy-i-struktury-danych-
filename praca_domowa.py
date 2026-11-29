"""Praca domowa po bloku 1.

1. Wyszukiwanie w OrderFlow. Uzupełnij szukaj_liniowo oraz zbuduj_indeks.
   Identyfikatory w danych są unikalne. Porównaj pojedyncze wyszukanie
   i serię zapytań z identyfikatorami trafionymi oraz brakującymi.
   W komentarzu porównaj koszt pesymistyczny wyszukiwań liniowych
   z przeciętnym kosztem podejścia ze słownikiem, wraz z budową indeksu.

2. Lista dwukierunkowa. Uzupełnij usun_wezel. Funkcja otrzymuje istniejący
   węzeł z listy, aktualizuje odnośniki sąsiadów i zwraca głowę po operacji.
   Sprawdź usunięcie głowy oraz środka na osobnych listach.

Sprawdzanie: python praca_domowa.py
"""

import unittest

from lekcja_3_haszowanie import ZAMOWIENIA


def szukaj_liniowo(zamowienia, identyfikator):
    """Zwróć zamówienie o podanym ID lub None."""
    raise NotImplementedError("Uzupełnij funkcję szukaj_liniowo.")


def zbuduj_indeks(zamowienia):
    """Zwróć słownik mapujący ID na całe zamówienie."""
    raise NotImplementedError("Uzupełnij funkcję zbuduj_indeks.")


def usun_wezel(head, wezel):
    raise NotImplementedError("Uzupełnij funkcję usun_wezel.")


def przykladowa_lista():
    a = {"value": 4, "prev": None, "next": None}
    b = {"value": 9, "prev": a, "next": None}
    c = {"value": 12, "prev": b, "next": None}
    a["next"], b["next"] = b, c
    return a, b, c


class TestIndeksu(unittest.TestCase):
    def test_wyszukiwanie_i_brak_wyniku(self):
        indeks = zbuduj_indeks(ZAMOWIENIA)
        for zamowienie in ZAMOWIENIA:
            identyfikator = zamowienie["id"]
            with self.subTest(identyfikator=identyfikator):
                self.assertEqual(szukaj_liniowo(ZAMOWIENIA, identyfikator), zamowienie)
                self.assertEqual(indeks[identyfikator], zamowienie)
        self.assertIsNone(szukaj_liniowo(ZAMOWIENIA, "ORD-9999"))
        self.assertIsNone(indeks.get("ORD-9999"))

    def test_puste_dane(self):
        self.assertEqual(zbuduj_indeks([]), {})
        self.assertIsNone(szukaj_liniowo([], "ORD-0001"))


class TestListyDwukierunkowej(unittest.TestCase):
    def test_usuniecie_glowy(self):
        a, b, c = przykladowa_lista()
        self.assertIs(usun_wezel(a, a), b)
        self.assertIsNone(b["prev"])
        self.assertIs(b["next"], c)
        self.assertIs(c["prev"], b)

    def test_usuniecie_srodka(self):
        a, b, c = przykladowa_lista()
        self.assertIs(usun_wezel(a, b), a)
        self.assertIs(a["next"], c)
        self.assertIs(c["prev"], a)


if __name__ == "__main__":
    unittest.main()

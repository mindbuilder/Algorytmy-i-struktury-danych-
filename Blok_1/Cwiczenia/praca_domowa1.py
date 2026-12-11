"""Praca domowa po bloku 1.

1. Wyszukiwanie w OrderFlow. Uzupełnij szukaj_liniowo oraz zbuduj_indeks.
   Identyfikatory w danych są unikalne. Porównaj pojedyncze wyszukanie
   i serię zapytań z identyfikatorami trafionymi oraz brakującymi.
   W komentarzu porównaj koszt pesymistyczny wyszukiwań liniowych
   z przeciętnym kosztem podejścia ze słownikiem, wraz z budową indeksu.

2. Lista dwukierunkowa. Uzupełnij usun_wezel. Funkcja otrzymuje istniejący
   węzeł z listy, aktualizuje odnośniki sąsiadów i zwraca głowę po operacji.
   Sprawdź usunięcie głowy oraz środka na osobnych listach.

Sprawdzanie: python praca_domowa1.py
"""

import unittest


ZAMOWIENIA = [
    {"id": "ORD-0001", "status": "NEW"},
    {"id": "ORD-0002", "status": "PAID"},
    {"id": "ORD-0003", "status": "PAID"},
    {"id": "ORD-0004", "status": "CANCELLED"},
]


# Analiza złożoności:
# - wyszukiwanie liniowe: O(n) dla jednego zapytania w przypadku pesymistycznym,
# - seria k zapytań liniowych: O(k * n),
# - budowa indeksu słownikowego: O(n),
# - wyszukanie w indeksie po kluczu: średnio O(1).
# Indeks jest opłacalny dla serii wielu zapytań.


def szukaj_liniowo(zamowienia, identyfikator):
    """Zwróć zamówienie o podanym ID lub None."""
    for zamowienie in zamowienia:
        if zamowienie["id"] == identyfikator:
            return zamowienie
    return None


def zbuduj_indeks(zamowienia):
    """Zwróć słownik mapujący ID na całe zamówienie."""
    return {zamowienie["id"]: zamowienie for zamowienie in zamowienia}


def usun_wezel(head, wezel):
    """Usuń węzeł i zwróć głowę listy dwukierunkowej.

    Operacja aktualizuje odnośniki usuwanego węzła i jego sąsiadów,
    dlatego jej złożoność czasowa wynosi O(1).
    """
    if wezel is None:
        return head

    poprzedni = wezel.get("prev")
    nastepny = wezel.get("next")

    if poprzedni is None:
        head = nastepny
    else:
        poprzedni["next"] = nastepny

    if nastepny is not None:
        nastepny["prev"] = poprzedni

    wezel["prev"] = None
    wezel["next"] = None
    return head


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

    def test_usuniecie_ogona(self):
        a, b, c = przykladowa_lista()
        self.assertIs(usun_wezel(a, c), a)
        self.assertIs(b["next"], None)
        self.assertIsNone(c["prev"])
        self.assertIsNone(c["next"])

    def test_usuniecie_jednoelementowej_listy(self):
        jedyny = {"value": 4, "prev": None, "next": None}
        self.assertIsNone(usun_wezel(jedyny, jedyny))


if __name__ == "__main__":
    unittest.main()

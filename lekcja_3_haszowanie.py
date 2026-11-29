"""Lekcja 3. Kolizje i zliczanie zamówień w OrderFlow.

1. Na kartce umieść klucze 7, 12, 4 i 9 w pięciu kubełkach.
   Numer kubełka to k % 5. Zapisz, które klucze porównasz
   podczas wyszukiwania brakującego klucza 17.
2. Uzupełnij policz_statusy(zamowienia). Przejdź po liście raz.
   Zwróć słownik, w którym kluczem jest status, a wartością liczba
   zamówień w tym statusie. Dla pustej listy zwróć pusty słownik.

Sprawdzanie: python lekcja_3_haszowanie.py
"""

import unittest


ZAMOWIENIA = [
    {"id": "ORD-0001", "status": "NEW"},
    {"id": "ORD-0002", "status": "PAID"},
    {"id": "ORD-0003", "status": "PAID"},
    {"id": "ORD-0004", "status": "CANCELLED"},
]


def policz_statusy(zamowienia):
    raise NotImplementedError("Uzupełnij funkcję policz_statusy.")


class TestRaportu(unittest.TestCase):
    def test_rozne_statusy(self):
        self.assertEqual(
            policz_statusy(ZAMOWIENIA),
            {"NEW": 1, "PAID": 2, "CANCELLED": 1},
        )

    def test_puste_dane(self):
        self.assertEqual(policz_statusy([]), {})


if __name__ == "__main__":
    unittest.main()

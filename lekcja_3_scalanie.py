"""Lekcja 3. Rekurencja i sortowanie przez scalanie.

Uzupełnij scal(lewa, prawa), używaną przez gotową funkcję sortowania.
Obie listy wejściowe są już uporządkowane. Porównuj ich bieżące
elementy, dopisuj mniejszy do wyniku i przesuń odpowiedni indeks.
Przy remisie wybierz element z lewej listy. Dopisz pozostałe elementy,
gdy jedna lista się skończy. Zachowaj obie listy wejściowe.

Zadanie dodatkowe: dla [7, 3, 5, 2, 5] i pivota 5 zapisz trzy grupy
elementów, mniejsze, równe i większe od pivota. Zaznacz grupy,
które trzeba jeszcze posortować w pokazanym wariancie Quick Sort.

Sprawdzanie: python lekcja_3_scalanie.py
"""

import unittest


def scal(lewa, prawa):
    raise NotImplementedError("Uzupełnij scalanie.")


def sortuj_przez_scalanie(dane):
    if len(dane) <= 1:
        return dane.copy()
    srodek = len(dane) // 2
    lewa = sortuj_przez_scalanie(dane[:srodek])
    prawa = sortuj_przez_scalanie(dane[srodek:])
    return scal(lewa, prawa)


class TestScalania(unittest.TestCase):
    def test_przeplatanie(self):
        self.assertEqual(scal([1, 4, 8], [2, 6]), [1, 2, 4, 6, 8])

    def test_puste_listy(self):
        self.assertEqual(scal([], []), [])
        self.assertEqual(scal([1, 2], []), [1, 2])
        self.assertEqual(scal([], [1, 2]), [1, 2])

    def test_duplikaty_i_zachowanie_wejscia(self):
        lewa, prawa = [2, 4], [1, 2, 5]
        self.assertEqual(scal(lewa, prawa), [1, 2, 2, 4, 5])
        self.assertEqual(lewa, [2, 4])
        self.assertEqual(prawa, [1, 2, 5])

    def test_sortowanie_przez_scalanie(self):
        self.assertEqual(sortuj_przez_scalanie([7, 3, 5, 2, 5]), [2, 3, 5, 5, 7])


if __name__ == "__main__":
    unittest.main()

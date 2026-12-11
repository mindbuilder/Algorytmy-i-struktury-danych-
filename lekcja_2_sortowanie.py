"""Lekcja 2. Sortowanie przez wstawianie.

Uzupełnij sortuj_przez_wstawianie(dane). Zwróć parę
(posortowana_kopia, liczba_porownan). Zachowaj listę wejściową.
Algorytm przesuwa większe elementy posortowanego prefiksu w prawo,
żeby zrobić miejsce dla wstawianego elementu.

Licz każde porównanie wartości, także to, które zatrzymuje przesuwanie.
Sprawdzenia indeksu nie wliczaj. Użyj jednego porównania wartości
na sprawdzany element. Porównaj wyniki dla list rosnącej i malejącej.
Zadanie dodatkowe: prześledź pełne sortowanie przez wybieranie dla
[7, 3, 5, 2] i wypisz stan listy po każdym przebiegu.

Sprawdzanie: python lekcja_2_sortowanie.py
"""
import unittest

# Sortowanie przez wybieranie dla [7, 3, 5, 2]:
# stan poczatkowy: [7, 3, 5, 2]
# po 1. przebiegu:  [2, 3, 5, 7]
# po 2. przebiegu:  [2, 3, 5, 7]
# po 3. przebiegu:  [2, 3, 5, 7]


def sortuj_przez_wstawianie(dane):
    wynik = dane.copy()
    liczba_porownan = 0

    for indeks in range(1, len(wynik)):
        wstawiany = wynik[indeks]
        pozycja = indeks

        while pozycja > 0:
            liczba_porownan += 1
            if wynik[pozycja - 1] <= wstawiany:
                break
            wynik[pozycja] = wynik[pozycja - 1]
            pozycja -= 1

        wynik[pozycja] = wstawiany

    return wynik, liczba_porownan


class TestSortowania(unittest.TestCase):
    def test_rosnaco(self):
        self.assertEqual(sortuj_przez_wstawianie([1, 2, 3, 4, 5]), ([1, 2, 3, 4, 5], 4))

    def test_malejaco(self):
        self.assertEqual(sortuj_przez_wstawianie([5, 4, 3, 2, 1]), ([1, 2, 3, 4, 5], 10))

    def test_duplikaty(self):
        self.assertEqual(sortuj_przez_wstawianie([2, 1, 2]), ([1, 2, 2], 2))

    def test_pusta_lista(self):
        self.assertEqual(sortuj_przez_wstawianie([]), ([], 0))

    def test_zachowuje_wejscie(self):
        dane = [7, 3, 5, 2]
        wynik, _ = sortuj_przez_wstawianie(dane)
        self.assertEqual(wynik, [2, 3, 5, 7])
        self.assertEqual(dane, [7, 3, 5, 2])
        self.assertIsNot(wynik, dane)


if __name__ == "__main__":
    unittest.main()

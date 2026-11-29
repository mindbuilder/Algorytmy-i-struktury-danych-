"""Lekcja 1. Usuwanie pierwszego wystąpienia z listy jednokierunkowej."""

# Uzupełnij usun(head, cel). Węzeł to słownik z polami value i next.

# Przepnij odnośniki w istniejącej liście i zwróć jej głowę po operacji.
# Usuń tylko pierwszy pasujący węzeł. Dla pustej listy zwróć None.
# Jeśli wartości nie ma w liście, zwróć dotychczasową głowę.

# Na koniec wyjaśnij, dlaczego usunięcie głowy kosztuje O(1),
# a wyszukanie dowolnej wartości może kosztować O(n).
# Porównaj usunięcie głowy z operacją pop(0) na list Pythona.

# Sprawdzanie: python lekcja_1_listy.py


import unittest


lista_dynamiczna = [4, 9, 1]

wezel_3 = {"value": 1, "next": None}
wezel_2 = {"value": 0, "next": wezel_3}
wezel_1 = {"value": 4, "next": wezel_2}
lista_jednokierunkowa = wezel_1 # głowa listy jednokierunkowej

print("Lista dynamiczna:", lista_dynamiczna)
print("Lista jednokierunkowa:", lista_jednokierunkowa)

print("=================================")
print("Po dodaniu elementu na początek:")

lista_dynamiczna.insert(0, 7)
lista_jednokierunkowa = {"value": 7, "next": lista_jednokierunkowa}
print("Lista dynamiczna:", lista_dynamiczna)
print("Lista jednokierunkowa:", lista_jednokierunkowa)
           

def usun(head, cel):
    if head is None:
        return None

    if head ["value"] ==cel:
        return head["next"]

    poprzedni = head
    aktualny = head["next"]

    while aktualny is not None:
        if aktualny["value"] == cel:
            poprzedni["next"] = aktualny["next"]
        return head

        poprzedni = aktualny
        aktualny = aktualny["next"]
    return head


def new_func():
    raise NotImplementedError("Uzupełnij funkcję usun.")


def zbuduj_liste(wartosci):
    head = None
    for wartosc in reversed(wartosci):
        head = {"value": wartosc, "next": head}
    return head


class TestUsuwania(unittest.TestCase):
    def test_srodek(self):
        head = zbuduj_liste([4, 9, 12])
        ostatni = head["next"]["next"]
        self.assertIs(usun(head, 9), head)
        self.assertIs(head["next"], ostatni)

    def test_glowa(self):
        head = zbuduj_liste([4, 9])
        druga = head["next"]
        self.assertIs(usun(head, 4), druga)

    def test_tylko_pierwsze_wystapienie(self):
        head = zbuduj_liste([4, 9, 9])
        drugie_wystapienie = head["next"]["next"]
        self.assertIs(usun(head, 9), head)
        self.assertIs(head["next"], drugie_wystapienie)

    def test_brak_wartosci(self):
        head = zbuduj_liste([4, 9])
        nastepny = head["next"]
        self.assertIs(usun(head, 12), head)
        self.assertIs(head["next"], nastepny)

    def test_pusta_lista(self):
        self.assertIsNone(usun(None, 4))


if __name__ == "__main__":
    unittest.main()

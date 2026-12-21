
import random
import pandas as pd


def generuj_towary(seed=42):
    """Generuje początkową listę 8 towarów."""

    generator = random.Random(seed)

    nazwy = [
        "Filtr oleju",
        "Filtr powietrza",
        "Klocki hamulcowe",
        "Tarcze hamulcowe",
        "Świeca zapłonowa",
        "Pasek rozrządu",
        "Akumulator",
        "Olej silnikowy"
    ]

    dane = []

    for nazwa in nazwy:
        dane.append({
            "nazwa": nazwa,
            "liczba": generator.randint(5, 50)
        })

    return pd.DataFrame(dane, columns=["nazwa", "liczba"])


def przyjecie(df, nazwa, n):
    """Zwiększa ilość istniejącego towaru."""

    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("Ilość musi być dodatnią liczbą całkowitą.")

    if not isinstance(nazwa, str) or not nazwa.strip():
        raise ValueError("Wpisz nazwę towaru.")

    wynik = df.copy()
    nazwa = nazwa.strip()

    znaleziony = wynik.index[wynik["nazwa"] == nazwa]

    if len(znaleziony) == 0:
        raise ValueError("Nie ma takiego towaru w magazynie!")

    indeks = znaleziony[0]

    wynik.at[indeks, "liczba"] = (
        int(wynik.at[indeks, "liczba"]) + n
    )

    return wynik


def wydanie(df, nazwa, n):
    """Zmniejsza ilość istniejącego towaru."""

    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("Ilość musi być dodatnią liczbą całkowitą.")

    if not isinstance(nazwa, str) or not nazwa.strip():
        raise ValueError("Wpisz nazwę towaru.")

    wynik = df.copy()
    nazwa = nazwa.strip()

    znaleziony = wynik.index[wynik["nazwa"] == nazwa]

    if len(znaleziony) == 0:
        raise ValueError("Nie ma takiego towaru w magazynie!")

    indeks = znaleziony[0]

    aktualny_stan = int(wynik.at[indeks, "liczba"])

    if aktualny_stan < n:
        raise ValueError("Za mało towaru w magazynie!")

    wynik.at[indeks, "liczba"] = aktualny_stan - n

    # Nie usuwamy towaru, nawet gdy jego stan wynosi 0.

    return wynik

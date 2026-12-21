import random
import pandas as pd


def generuj_towary(seed=42):
    """Generuje przykładowe towary z powtarzalnymi stanami."""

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

    towary = []

    for nazwa in nazwy:
        towary.append({
            "nazwa": nazwa,
            "liczba": generator.randint(5, 50)
        })

    return pd.DataFrame(towary, columns=["nazwa", "liczba"])


def przyjecie(df, nazwa, n):
    """Dodaje towar do magazynu lub zwiększa jego stan."""

    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("Ilość musi być dodatnią liczbą całkowitą.")

    if not isinstance(nazwa, str) or not nazwa.strip():
        raise ValueError("Nazwa towaru nie może być pusta.")

    wynik = df.copy()
    nazwa = nazwa.strip()

    if nazwa in wynik["nazwa"].values:
        indeks = wynik.index[wynik["nazwa"] == nazwa][0]
        wynik.at[indeks, "liczba"] += n
    else:
        nowy_towar = pd.DataFrame([
            {"nazwa": nazwa, "liczba": n}
        ])

        wynik = pd.concat(
            [wynik, nowy_towar],
            ignore_index=True
        )

    return wynik


def wydanie(df, nazwa, n):
    """Zmniejsza stan magazynowy wybranego towaru."""

    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("Ilość musi być dodatnią liczbą całkowitą.")

    if not isinstance(nazwa, str) or not nazwa.strip():
        raise ValueError("Nazwa towaru nie może być pusta.")

    wynik = df.copy()
    nazwa = nazwa.strip()

    if nazwa not in wynik["nazwa"].values:
        raise ValueError("Nie ma takiego towaru w magazynie.")

    indeks = wynik.index[wynik["nazwa"] == nazwa][0]

    if wynik.at[indeks, "liczba"] < n:
        raise ValueError("Za mało towaru w magazynie!")

    wynik.at[indeks, "liczba"] -= n

    # Towar pozostaje w tabeli nawet wtedy, gdy stan wynosi 0.

    return wynik

import streamlit as st
import pandas as pd

from magazyn import generuj_towary, przyjecie, wydanie


# --------------------------------
# KONFIGURACJA APLIKACJI
# --------------------------------

st.set_page_config(
    page_title="System magazynowy",
    page_icon="📦",
    layout="wide"
)

st.title("📦 SYSTEM ZARZĄDZANIA MAGAZYNEM")
st.caption("Magazyn części samochodowych")
st.divider()


# --------------------------------
# INICJALIZACJA DANYCH
# --------------------------------

# Dane generujemy tylko raz na sesję
if "towary" not in st.session_state:
    st.session_state.towary = generuj_towary(seed=42)


# Pobranie aktualnych danych
df = st.session_state.towary


# --------------------------------
# NAJWAŻNIEJSZE INFORMACJE
# --------------------------------

st.subheader("📊 Podsumowanie magazynu")

kol1, kol2, kol3 = st.columns(3)

liczba_towarow = len(df)
suma_sztuk = int(df["liczba"].sum())
niski_stan = int((df["liczba"] <= 5).sum())

kol1.metric(
    "Rodzaje towarów",
    liczba_towarow
)

kol2.metric(
    "Łączna liczba sztuk",
    suma_sztuk
)

kol3.metric(
    "Niski stan magazynowy",
    niski_stan
)

st.divider()


# --------------------------------
# WYKRES STANÓW MAGAZYNOWYCH
# --------------------------------

st.subheader("📈 Stany magazynowe poszczególnych towarów")

# Sortowanie towarów według liczby sztuk
wykres = df.sort_values(
    by="liczba",
    ascending=False
).set_index("nazwa")

# Wykres aktualizuje się po każdej operacji
st.bar_chart(
    wykres[["liczba"]],
    horizontal=True,
    x_label="Nazwa towaru",
    y_label="Liczba sztuk"
)

st.caption(
    "Wykres przedstawia aktualną liczbę sztuk każdego produktu."
)

st.divider()


# --------------------------------
# OPERACJE MAGAZYNOWE
# --------------------------------

st.subheader("🔄 Operacje magazynowe")

with st.form("formularz_magazynowy"):

    nazwa = st.text_input(
        "Towar",
        placeholder="Np. Filtr oleju"
    )

    ilosc = st.number_input(
        "Ilość",
        min_value=1,
        value=1,
        step=1
    )

    operacja = st.radio(
        "Rodzaj operacji",
        ["Przyjęcie", "Wydanie"],
        horizontal=True
    )

    zatwierdz = st.form_submit_button(
        "Zatwierdź operację",
        use_container_width=True
    )

    if zatwierdz:

        try:
            if not nazwa.strip():
                raise ValueError("Wpisz nazwę towaru.")

            if operacja == "Przyjęcie":

                # Zwiększenie stanu magazynowego
                st.session_state.towary = przyjecie(
                    st.session_state.towary,
                    nazwa,
                    int(ilosc)
                )

                st.success(
                    f"Przyjęto {ilosc} szt. produktu: {nazwa}"
                )

            else:

                # Zmniejszenie stanu magazynowego
                st.session_state.towary = wydanie(
                    st.session_state.towary,
                    nazwa,
                    int(ilosc)
                )

                st.success(
                    f"Wydano {ilosc} szt. produktu: {nazwa}"
                )

        except ValueError as blad:
            st.error(str(blad))


# --------------------------------
# AKTUALIZACJA DANYCH PO OPERACJI
# --------------------------------

# Pobieramy najnowszy stan magazynu
# Dzięki temu wykres, tabela i statystyki są aktualne

df = st.session_state.towary


# --------------------------------
# WYSZUKIWANIE TOWARÓW
# --------------------------------

st.divider()

st.subheader("🔎 Wyszukiwanie towarów")

szukaj = st.text_input(
    "Wpisz nazwę produktu",
    placeholder="Np. Akumulator"
)

if szukaj:
    wynik = df[
        df["nazwa"].str.contains(
            szukaj,
            case=False,
            na=False
        )
    ]
else:
    wynik = df


# --------------------------------
# TABELA MAGAZYNOWA
# --------------------------------

st.subheader("📋 Aktualny stan magazynu")

st.dataframe(
    wynik,
    use_container_width=True,
    hide_index=True
)


# --------------------------------
# KONTROLA NISKIEGO STANU
# --------------------------------

st.divider()

st.subheader("⚠️ Kontrola stanów magazynowych")

niski_stan_df = st.session_state.towary[
    st.session_state.towary["liczba"] <= 5
]

if not niski_stan_df.empty:

    st.warning(
        "Uwaga! Niektóre towary mają niski stan magazynowy."
    )

    st.dataframe(
        niski_stan_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.success(
        "Wszystkie towary mają odpowiedni stan magazynowy."
    )


st.divider()

st.caption(
    "System magazynowy – dane przechowywane wyłącznie w pamięci sesji."
)

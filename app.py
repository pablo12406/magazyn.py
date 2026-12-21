import streamlit as st
import pandas as pd

from magazyn import generuj_towary, przyjecie, wydanie


# Konfiguracja strony
st.set_page_config(
    page_title="System magazynowy",
    page_icon="📦",
    layout="centered"
)

st.title("📦 System zarządzania magazynem")
st.write("Magazyn części samochodowych")

st.divider()


# Dane generowane tylko raz na sesję
if "towary" not in st.session_state:
    st.session_state.towary = generuj_towary(seed=42)


# Podstawowe informacje
df = st.session_state.towary

st.subheader("Stan magazynu")

col1, col2, col3 = st.columns(3)

col1.metric("Liczba rodzajów towarów", len(df))
col2.metric("Łączna liczba sztuk", int(df["liczba"].sum()))
col3.metric(
    "Towary z niskim stanem",
    int((df["liczba"] <= 5).sum())
)

st.divider()


# Formularz przyjęcia i wydania
st.subheader("Operacje magazynowe")

with st.form("formularz_magazynowy"):

    nazwa = st.text_input("Towar")

    ilosc = st.number_input(
        "Ilość",
        min_value=1,
        step=1,
        value=1
    )

    operacja = st.radio(
        "Rodzaj operacji",
        ["Przyjęcie", "Wydanie"],
        horizontal=True
    )

    zatwierdz = st.form_submit_button("Zatwierdź operację")

    if zatwierdz:
        try:
            if not nazwa.strip():
                raise ValueError("Wpisz nazwę towaru.")

            if operacja == "Przyjęcie":
                st.session_state.towary = przyjecie(
                    st.session_state.towary,
                    nazwa,
                    int(ilosc)
                )

                st.success(
                    f"Przyjęto {ilosc} szt. towaru: {nazwa}"
                )

            else:
                st.session_state.towary = wydanie(
                    st.session_state.towary,
                    nazwa,
                    int(ilosc)
                )

                st.success(
                    f"Wydano {ilosc} szt. towaru: {nazwa}"
                )

        except ValueError as blad:
            st.error(str(blad))


st.divider()


# Dodatkowa funkcja: wyszukiwanie towarów
st.subheader("🔎 Wyszukiwanie towarów")

szukaj = st.text_input("Wpisz nazwę szukanego towaru")

df = st.session_state.towary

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


# Wyświetlenie tabeli
st.subheader("Tabela magazynowa")

st.dataframe(
    wynik,
    use_container_width=True,
    hide_index=True
)


# Informacja o niskim stanie magazynowym
st.divider()

st.subheader("⚠️ Kontrola stanów magazynowych")

niski_stan = st.session_state.towary[
    st.session_state.towary["liczba"] <= 5
]

if len(niski_stan) > 0:
    st.warning("Niektóre towary mają niski stan magazynowy:")

    st.dataframe(
        niski_stan,
        use_container_width=True,
        hide_index=True
    )
else:
    st.success("Wszystkie towary mają odpowiedni stan magazynowy.")

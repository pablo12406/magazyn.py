
import streamlit as st
import pandas as pd

from magazyn import generuj_towary, przyjecie, wydanie


# --------------------------------
# KONFIGURACJA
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
# DANE MAGAZYNOWE
# --------------------------------

if "towary" not in st.session_state:
    st.session_state.towary = generuj_towary(seed=42)

df = st.session_state.towary


# --------------------------------
# PODSUMOWANIE MAGAZYNU
# --------------------------------

st.subheader("📊 Podsumowanie magazynu")

kol1, kol2, kol3 = st.columns(3)

kol1.metric(
    "Rodzaje towarów",
    len(df)
)

kol2.metric(
    "Łączna liczba sztuk",
    int(df["liczba"].sum())
)

kol3.metric(
    "Niski stan magazynowy",
    int((df["liczba"] <= 5).sum())
)

st.divider()


# --------------------------------
# WYKRES PIONOWY
# --------------------------------

st.subheader("📈 Aktualne stany magazynowe")

# Przygotowanie danych do wykresu
wykres = df.set_index("nazwa")[["liczba"]]

# Wykres pionowy
st.bar_chart(
    wykres,
    horizontal=False,
    x_label="Towar",
    y_label="Liczba sztuk",
    color="#3498DB"
)

st.caption(
    "Wykres przedstawia aktualną ilość każdego produktu w magazynie."
)

st.divider()


# --------------------------------
# OPERACJE MAGAZYNOWE
# --------------------------------

st.subheader("🔄 Przyjęcie i wydanie towaru")

# Lista istniejących produktów
lista_towarow = st.session_state.towary["nazwa"].tolist()

with st.form("formularz_magazynowy"):

    nazwa = st.selectbox(
        "Wybierz towar",
        lista_towarow
    )

    ilosc = st.number_input(
        "Ilość sztuk",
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
            if operacja == "Przyjęcie":

                st.session_state.towary = przyjecie(
                    st.session_state.towary,
                    nazwa,
                    int(ilosc)
                )

                st.success(
                    f"Przyjęto {ilosc} szt. produktu: {nazwa}"
                )

            else:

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


st.divider()


# --------------------------------
# AKTUALNE DANE
# --------------------------------

# Pobieramy dane po wykonanej operacji
df = st.session_state.towary


# --------------------------------
# WYSZUKIWANIE
# --------------------------------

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
    "System magazynowy – dane przechowywane w pamięci sesji."
)

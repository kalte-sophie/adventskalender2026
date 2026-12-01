from datetime import date
from pathlib import Path
import streamlit as st

# --------------------------------------------------
# Grundeinstellungen
# --------------------------------------------------

st.set_page_config(
    page_title="Adventskalender der Alterungsmechanismen und anderen spannenden Themen",
    page_icon="🎄",
    layout="wide"
)

st.title("🎄 Adventskalender der Alterungsmechanismen und anderen spannenden Themen")
st.caption("24 kleine Überraschungen aus der Welt der Werkstoffe")

# Für Tests auf True setzen.
# Vor der Veröffentlichung auf False stellen.
TESTMODUS = False

JAHR = 2026

BILDER = Path(__file__).parent / "images"

heute = date.today()


# --------------------------------------------------
# Session State
# --------------------------------------------------

if "tag" not in st.session_state:
    st.session_state.tag = None


# --------------------------------------------------
# Adventskalender mit 24 Türchen
# --------------------------------------------------

for reihe in range(4):

    spalten = st.columns(6)

    for spalte in range(6):

        tag = reihe * 6 + spalte + 1

        freigegeben = (
            TESTMODUS
            or (
                heute.year == JAHR
                and heute.month == 12
                and heute.day >= tag
            )
            or heute.year > JAHR
        )

        with spalten[spalte]:

            if st.button(
                f"{'🎁' if freigegeben else '🔒'} {tag}",
                key=f"tag_{tag}",
                disabled=not freigegeben,
                use_container_width=True
            ):
                st.session_state.tag = tag


# --------------------------------------------------
# Inhalt des geöffneten Türchens
# --------------------------------------------------

if st.session_state.tag is not None:

    tag = st.session_state.tag

    st.divider()

    st.subheader(f"🎁 {tag}. Dezember")

    bild = BILDER / f"{tag:02d}.png"

    if bild.exists():

        st.image(
            str(bild),
            width=550
        )

    elif tag == 1:

        st.markdown("Warum haben Chloridionen Hausverbot bei rostfreien Stählen?")

        st.markdown("Na weil sie immer Löcher in die Einrichtung machen. 😂😂😂")
        st.markdown("**FunFact**:")
        st.markdown("Lochkorrosion, K01, ist der erste Eintrag im Katalog der Alterungsmechanismen (KATAM)")
        st.markdown("Der KATAM ist ein wichtiges Referenzdokument in der Alterungsüberwachung.")

    else:

        st.info(
            "Hier wartet bald eine Überraschung! 🎄"
        )

    if st.button("Schliessen"):

        st.session_state.tag = None
        st.rerun()
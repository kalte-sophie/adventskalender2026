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


    elif tag == 2:

        st.markdown("Es war einmal ein Eisen.")
        st.markdown("Es war stark, zuverlässig und eigentlich ganz zufrieden mit sich.")
        st.markdown("Doch eines Tages begegnete es dem Kohlenstoff.")
        st.markdown("„Komm“, sagte der Kohlenstoff, „zusammen können wir viel mehr.“")
        st.markdown("Und so eintstand eine tolle Freundschaft.")
        st.markdown("Der Stahl war geboren. ✨")
        st.markdown("Im Laufe der Jahre kamen weitere Freunde dazu.")
        st.markdown("Chrom brachte Korrosionsbeständigkeit,")
        st.markdown("Nickel half unter anderem bei Zähigkeit und Gefügestabilität,")
        st.markdown("und Molybdän machte sich dort nützlich, wo es etwas anspruchsvoller wurde.")
        st.markdown("Manche Stähle wurden weich und gut formbar, andere hart und hochfest.")
        st.markdown("Manche hielten Hitze aus, andere Kälte, Druck oder eine ziemlich ungemütliche chemische Umgebung.")
        st.markdown("Doch ganz gleich, wie gut die Legierung war:")
        st.markdown("Auch Stahl wird älter.")




    elif tag == 3:

        st.markdown("### 🕯️ Advent, Advent, ein Lichtlein brennt ...")

        st.markdown("### 🎄 Eine kleine Reise durchs elektromagnetische Weihnachtsspektrum")

        st.markdown(
            """
            **lange Wellenlänge**  ⟵━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━⟶  **kurze Wellenlänge**  
            **niedrige Frequenz**  ⟵━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━⟶  **hohe Frequenz**
            """
        )

        spalten = st.columns(6)

        with spalten[0]:

            st.markdown("### 📻")

            st.markdown("**Radiowellen**")

            st.write("🎶 Jingle Bells und Last Christmas im Radio")

            st.markdown("**Weihnachtsfaktor**")

            st.write("🎄🎄🎄🎄🎄")

        with spalten[1]:

            st.markdown("### ♨️")

            st.markdown("**Infrarot**")

            st.write("🔥 Wohlige Wärme von Kerzen und aus dem Kamin")

            st.markdown("**Weihnachtsfaktor**")

            st.write("🎄🎄🎄🎄🎄")

        with spalten[2]:

            st.markdown("### 🌈")

            st.markdown("**Sichtbares Licht**")

            st.write("✨ Weihnachtsbeleuchtung in der Stadt")

            st.markdown("**Weihnachtsfaktor**")

            st.write("🎄🎄🎄🎄🎄")

        with spalten[3]:

            st.markdown("### ☀️")

            st.markdown("**UV-Strahlung**")

            st.write("😎 Im Dezember in Wallisellen eher Mangelware")

            st.markdown("**Weihnachtsfaktor**")

            st.write("🎄")

        with spalten[4]:

            st.markdown("### 🩻")

            st.markdown("**Röntgenstrahlung**")

            st.write("🎁 Was steckt wohl im Geschenk?")

            st.markdown("**Weihnachtsfaktor**")

            st.write("🎄")

            st.markdown("**Strahlenschutzfaktor**")

            st.write("☢️☢️☢️")

        with spalten[5]:

            st.markdown("### ☢️")

            st.markdown("**Gammastrahlung**")

            st.write("⭐ Der Stern von Bethlehem, wer weiss?")

            st.markdown("**Weihnachtsfaktor**")

            st.write("🤷")

            st.markdown("**Strahlenschutzfaktor**")

            st.write("☢️☢️☢️☢️☢️")

        st.divider()

        st.markdown(

            """

            **Fun Fact**


            Vom Weihnachtslied bis zur Gammastrahlung.
            
            Die strahlende Kerze am Adventskranz und die Dosis im Kraftwerk. 
            
            Sie sind alle sehr sehr weit entfernte Verwandte. 
            
            Alles gehört zur gleichen Familie der **elektromagnetischen Strahlung**.

            """

        )


    else:

        st.info(
            "Hier wartet bald eine Überraschung! 🎄"
        )

    if st.button("Schliessen"):

        st.session_state.tag = None
        st.rerun()
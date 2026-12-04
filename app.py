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

    elif tag == 4:
        st.header("⚒️ Glück auf!")
        st.caption("""
        "Glück auf!" ist ein deutschsprachiger Bergmannsgruss und beschreibt die Hoffnung der Bergleute es mögen sich doch neue Erzgänge auftun.
        """)

        st.write(
            """
            Heute ist **Barbara-Tag**! 

            Die heilige Barbara gilt unter anderem als **Schutzpatronin der Bergleute**.
            
            
            Der Barbara Tag heute ist also ein guter Anlass einmal ganz an den Anfang unserer
            Werkstoffgeschichte zurückzugehen.

            Denn bevor aus Stahl eine Rohrleitung, eine Schraube oder ein Behälter wird,
            beginnt seine Geschichte viel tiefer unten:

            im Berg 🏔️, oder wie es im Bergbau auch heisst *unter Tage*. ⛏️
            """
        )

        st.subheader("🌍 Wo gibt es denn überall Eisenerz?")

        st.write(
            """
            **Eisenerz** ist ein natürlich vorkommender mineralischer Rohstoff,
            aus dem Eisen gewonnen werden kann.

            Das Eisen liegt darin nicht als reines Metall vor, sondern überwiegend
            chemisch gebunden. Die häufigste Form ist **Eisenoxid**.

            Eisenerz wird heute in vielen Regionen der Erde abgebaut.
            
            Die mit Abstand größten Förderländer sind akutell **Australien**,
            **Brasilien** (im Amazonasurwald, in der Serra dos Carajás, ist die grösste Eisenerzlagerstätte der Welt), China und Indien.

            Weitere große Produzenten sind unter anderem **Russland,
            Kanada und Südafrika**.
            """
        )

        st.image(
            "bild04.png",
            caption="Eisenerzförderung weltweit – Quelle: Wikimedia Commons / Autor: Jklamo ",
            use_container_width=True
        )


        st.info(
            """
            💭 **Ein kleiner Gedanke am Rande**

            Rohstoffe sind nicht nur eine Frage der Geologie.

            Wo Rohstoffe vorkommen, wem die Minen gehören, wer sie abbaut,
            wo verarbeitet wird und wer am Ende an der Wertschöpfung verdient,
            sind auch **wirtschaftliche, politische und gesellschaftliche Fragen**.
            Rohstoffvorkommen sind im wahrsten Sinne des Wortes Schätze für eine Region.  
            Wer allerdings die Macht darüber hat ist oft auch Grund für Konflikte und sogar Kriege. 
            """
        )

    elif tag == 5:
        st.header("🍷🔥 Glühwein")

        st.write("""
        Weil Wochenende ist, gibt es heute keine Wissenschaft, keine Werkstoffe und keine Weiterbildung.

        Stattdessen heisse Getränke und ein bisschen Musik. 🎶

        Ein bisschen melancholisch.
        Ein bisschen schräg.
        Und irgendwie ziemlich cool. 
        
        🎶 Bühne frei für *Die Nowak* mit ihrem Song **Glühwein**:
        """)

        st.video("https://www.youtube.com/watch?v=Zs5cgfYYeJ0&list=RDZs5cgfYYeJ0&start_radio=1")


    elif tag == 6:
        st.header("🎅 Der Samichlaus ist unterwegs")

        st.write("""
        Bevor es 🍊🥜🍫 gibt,
        muss natürlich noch die entscheidende Frage geklärt werden:

        **Wie vorbildlich warst du dieses Jahr im Büro?** 😇

        Sei ehrlich und setzte den Slider von 0 = ähm … 😬 bis 10 = vorbildlich 😇. 
        
        Der Samichlaus weiß sowieso Bescheid. 👀
        """)

        st.subheader("📜 Das Büro-Sündenregister")

        stunden = st.slider(
            "⏱️ Stundenerfassung immer rechtzeitig gemacht?",
            0, 10, 5
        )

        schreibtisch = st.slider(
            "✨ Schreibtisch am Ende des Arbeitstages sauber hinterlassen?",
            0, 10, 5
        )


        antworten = st.slider(
            "📩 „Allen antworten“ nur verwendet, wenn wirklich alle die Antwort brauchten?",
            0, 10, 5
        )



        # Durchschnitt aus allen Antworten berechnen
        punkte = (
                         stunden
                         + schreibtisch
                         + antworten
                 ) / 3

        # Anzahl der Leckereien bestimmen
        anzahl = round(punkte / 2)

        st.divider()

        st.subheader("Dein Samichlaus-Säckli")

        if anzahl > 0:
            st.markdown("### " + "🍊 " * anzahl)
            st.markdown("### " + "🥜 " * anzahl)
            st.markdown("### " + "🍫 " * anzahl)

        if punkte >= 8:
            st.success(
                "🎅 Der Samichlaus ist beeindruckt! "
                "Du warst dieses Jahr offenbar unerträglich vorbildlich. 😇"
            )

        elif punkte >= 5:
            st.info(
                "🎅 Gar nicht schlecht! "
                "Über ein paar kleinere Verfehlungen sieht der Samichlaus großzügig hinweg."
            )

        elif punkte >= 3:
            st.warning(
                "🤨 Hmmm ... der Samichlaus blättert auffällig lange in seinem Buch. "
                "Immerhin: Ein bisschen was ist noch im Säckli."
            )

        else:
            st.error(
                "😬 Oh. Der Samichlaus hat die Schokolade wieder aus dem Sack genommen. "
                "Aus der Ferne hört man bereits Knecht Rupprecht ..."
            )


    elif tag == 7:
        st.header("📜 Wenn Metallurgen dichten. Eine Ode an die Korrosion.")

        st.write("""
        ### Rust’s a Must
        """)
        st.caption("by R.B. Ross")

        st.write("""

        Mighty ships upon the ocean
        
        Suffer from severe corrosion;
        
        Even those that stay at dock side
        
        Are rapidly becoming oxide.
        
        Alas, that piling in the sea
        
        is mostly Fe2O3
        
        ‘Cause when the wind is salt and gusty
        
        Things are getting awful rusty.
        
       
       
        We can measure it, we can test it;
        
        We can halt it or arrest it;
        
        We can gather it and weigh it;
        
        We can coat it, we can spray it;
        
        We can examine and dissect it;
        
        We can cathodically protect it.
        
        We can pick it up and drop it
        
        But heaven knows, we’ll never stop it.
        
        So here’s to rust: no doubt about it,
        
        Most of us would stave without it.  
        """)

        st.info("Danke an Mike für den Hinweis zu diesem Gedicht. 🙏")
    else:

        st.info(
            "Hier wartet bald eine Überraschung! 🎄"
        )

    if st.button("Schliessen"):

        st.session_state.tag = None
        st.rerun()
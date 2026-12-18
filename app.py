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
    # region 1
    elif tag == 1:

        st.markdown("Warum haben Chloridionen Hausverbot bei rostfreien Stählen?")

        st.markdown("Na weil sie immer Löcher in die Einrichtung machen. 😂😂😂")
        st.markdown("**FunFact**:")
        st.markdown("Lochkorrosion, K01, ist der erste Eintrag im Katalog der Alterungsmechanismen (KATAM)")
        st.markdown("Der KATAM ist ein wichtiges Referenzdokument in der Alterungsüberwachung.")

    # endregion 1

    # region 2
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

    # endregion 2

    # region 3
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
    # endregion 3

    # region 4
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

    # endregion 4

    # region 5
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

    # endregion 5

    # region 6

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

    # endregion 6

    # region 7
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
        
        Most of us would starve without it.  
        """)

        st.info("Danke an Mike für den Hinweis zu diesem Gedicht. 🙏")

    # endregion 7

    # region 8

    elif tag == 8:
        st.header("🎄 Vertrauen ist gut, Kontrolle ist besser!")

        st.markdown("""
        ### ⭐⭐⭐⭐⭐

        **Was haben eine Fünf-Sterne-Bewertung und ein Kontrollkörper Typ 2 gemeinsam?**

        Fünf Sterne sehen gut aus. Aber ob die Qualität stimmt,
        muss trotzdem überprüft werden! 😂🤣
        """)

        st.divider()

        st.write("""
        Bei der **Farbeindringprüfung (PT)** werden Fehler sichtbar gemacht,
        die zur Oberfläche hin offen sind.

        Doch woher wissen wir, ob unser Prüfverfahren zuverlässig funktioniert?

        Hier kommt der **Kontrollkörper Typ 2 nach EN ISO 3452-3** ins Spiel!

        Er besitzt fünf künstlich erzeugte, sternförmige Risse
        unterschiedlicher Grösse sowie vier Bereiche mit
        unterschiedlicher Oberflächenrauheit.

        Damit lässt sich regelmässig überprüfen:

        - **Anzeigefähigkeit:** Werden die künstlichen Risse zuverlässig angezeigt?
        - **Zwischenreinigung:** Wird überschüssiges Eindringmittel ausreichend entfernt?

        Durch den Vergleich mit einem dokumentierten Referenzzustand
        können Veränderungen des Prüfmittelsystems erkannt werden.
        """)

        st.divider()

        st.subheader("🎅 Neu im Sortiment: Die Weihnachtsedition!")

        st.write("""
        Warum immer nur sternförmige Risse?

        Pünktlich zur Weihnachtszeit gibt es den Kontrollkörper Typ 2
        jetzt auch mit fünf festlichen Tannenbäumchen! 🎄

        **Erhältlich in Rot-Weiss und fluoreszierender X-mas-Edition!**

        Jetzt bestellen, solange der Vorrat reicht! 🎁
        """)

        st.image(
            "bild08.png",
            use_container_width=True
        )

        st.caption(
            "⚠️ Nur zur Festtagsprüfung, nicht normkonform! 😉"
        )

    # endregion 8

    # region 9
    elif tag == 9:

        st.header("🎄 Familientreffen bei den rostfreien Stählen")

        st.write("""
        Sie tragen alle denselben Familiennamen: **Rostfrei**.

        Und wie das in manchen Familien so ist,
        von aussen sehen sie alle gleich aus!

        Sieben Familienmitglieder, sieben Persönlichkeiten.

        **Vorhang auf für die rostfreie Weihnachtsfamilie!** 🎅
        """)

        st.divider()

        st.subheader("👑 Oma 304 – Das Familienoberhaupt")
        st.caption("1.4301 | X5CrNi18-10 | AISI 304")

        st.write("""
        Oma 304 ist die unangefochtene Chefin der Familie.

        Seit Jahrzehnten hält sie die Familie zusammen.
        Bewährt, vielseitig und überzeugt, dass früher
        sowieso alles besser war.

        Besonders stolz ist sie auf ihre **Passivschicht**.

        Eine hauchdünne, chromreiche Oxidschicht,
        die sie vor Korrosion schützt.

        Oma nennt sie liebevoll ihre **Anti-Aging-Creme**. 💅✨

        Und wehe, jemand kratzt daran!

        Wobei Oma ganz gelassen bleibt:
        Unter geeigneten Bedingungen bildet sich ihre
        Passivschicht nämlich von selbst wieder neu.

        **Ihr Lieblingssatz:**

        *«Meine Lieben, das Geheimnis ewiger Jugend?
        Genügend Chrom und eine gute Passivschicht!»* 👵✨

        Allerdings weiss Oma auch:
        Bei Chloriden und ungünstigen Umgebungsbedingungen
        kann selbst ihre wunderbare Schutzschicht versagen.

        Aber darüber spricht man beim Weihnachtsessen lieber nicht. 
        """)

        st.divider()

        st.subheader("🍪 Tochter 304L – Die Figurbewusste")
        st.caption("1.4306 | X2CrNi19-11 | AISI 304L")

        st.write("""
        Sie ist ganz die Mama, nur etwas moderner.

        Sie achtet penibel auf ihren Kohlenstoffgehalt.

        Low Carb ist für sie keine Modeerscheinung,
        sondern Lebenseinstellung.

        **Ihr Mantra:**

        *«Kohlenstoff? Nein danke, ich achte auf meine Linie!»* 

        Mit ihrem niedrigen Kohlenstoffgehalt reduziert sie
        das Risiko der Chromkarbidbildung und damit
        der Sensibilisierung.

        **Kohlenstoffgehalt:** max. 0,03 Gew.-%
        """)

        st.divider()

        st.subheader("🛡️ Tante 321 – Die Übervorsichtige")
        st.caption("1.4541 | X6CrNiTi18-10 | AISI 321")

        st.write("""
        Sie verlässt das Haus grundsätzlich nicht ohne
        ihren persönlichen Bodyguard: **Titan**.

        Der kümmert sich um den Kohlenstoff,
        bevor dieser mit Chrom irgendwelchen Unsinn anstellen kann.

        **Ihr Lieblingssatz:**

        *«Ohne meinen Titan gehe ich nirgendwohin!»* 

        Titan bindet bevorzugt Kohlenstoff und vermindert
        dadurch die Bildung von Chromkarbiden.

        **Besonderheit:** Titanstabilisiert
        """)

        st.divider()

        st.subheader("🧐 Onkel 347 – Der Besserwisser")
        st.caption("1.4550 | X6CrNiNb18-10 | AISI 347")

        st.write("""
        Er ist überzeugt, dass seine Methode die beste ist.

        Während Tante 321 auf Titan schwört,
        setzt er demonstrativ auf **Niob**.

        An jedem Weihnachtsessen führen die beiden
        dieselbe Diskussion.

        **Sein Überzeugung:**

        *«Titan? Also ICH vertraue auf Niob!»* 😏

        Auch Niob bindet Kohlenstoff und vermindert
        dadurch die Bildung von Chromkarbiden.

        **Besonderheit:** Niobstabilisiert
        """)

        st.divider()

        st.subheader("🧂 Onkel 316 – Der Feinschmecker")
        st.caption("1.4401 | X5CrNiMo17-12-2 | AISI 316")

        st.write("""
        Er hat einen etwas gehobenen Geschmack
        und bringt grundsätzlich sein eigenes **Molybdän** mit.

        Beim Weihnachtsessen wird er allerdings nervös,
        sobald jemand zum Salzstreuer greift.

        **Sein Lieblingssatz:**

        *«Kann mir bitte jemand sagen,
        wie hoch hier die Chloridkonzentration ist?!»* 😱

        Molybdän verbessert insbesondere die Beständigkeit
        gegen Loch- und Spaltkorrosion.

        Aber auch Onkel 316 ist nicht gegen alles immun!
        """)

        st.divider()

        st.subheader("🎁 Cousine 316L – Die Perfektionistin")
        st.caption("1.4404 | X2CrNiMo17-12-2 | AISI 316L")

        st.write("""
        Sie hat alles im Griff.

        **Low Carbon?** Selbstverständlich!

        **Molybdän?** Natürlich!

        Die Weihnachtsgeschenke sind bereits im Oktober
        eingepackt, alphabetisch sortiert und mit einer
        Excel-Liste dokumentiert.

        **Ihr Motto:**

        *«Gute Vorbereitung ist alles!»* 

        Sie verbindet einen niedrigen Kohlenstoffgehalt
        mit einer verbesserten Beständigkeit gegen
        bestimmte lokale Korrosionsmechanismen.

        **Kohlenstoffgehalt:** max. 0,03 Gew.-%
        """)

        st.divider()

        st.subheader("🔍 Cousin 316Ti – Der Sicherheitsbeauftragte")
        st.caption("1.4571 | X6CrNiMoTi17-12-2 | AISI 316Ti")

        st.write("""
        Er vertraut niemandem und schon gar nicht dem Zufall.

        **Molybdän und Titan** gehören für ihn zur Grundausstattung.

        Bevor die Familie die Kerzem am Weihnachtsbaum anzündet,
        verlangt er eine Gefährdungsbeurteilung,
        einen unterschriebenen Freigabeschein und eine Notfallübung mit allen Anwesenden.

        **Sein grösste Angst:**

        *«Moment! Ist das überhaupt qualifiziert?!»* 😂

        **Besonderheiten:** Molybdänhaltig und titanstabilisiert
        """)

        st.divider()


        st.success("""
        🎄 **Die grosse Familienweisheit**

        Rostfrei ist eben nicht gleich rostfrei!

        Jedes Familienmitglied hat seine besonderen Stärken.
        Aber auch rostfreie Stähle können korrodieren.

        Entscheidend sind immer die Einsatzbedingungen
        und die relevanten Korrosionsmechanismen.
        """)

        st.write("""
        🎅 **Und die wichtigste Erkenntnis des Weihnachtsabends?**

        *Man kann sich seine Familie nicht aussuchen.*

        **Den passenden Werkstoff zum Glück schon!** 😂🎄
        """)

    # endregion 9

    # region 10

    elif tag == 10:
        st.header("Licht im Dunkeln 💡")

        st.subheader("Wie entsteht Licht?")

        st.write("""
        Licht kann auf unterschiedliche Weise entstehen:

        - **Temperaturstrahlung:** Ein stark erhitzter Körper beginnt
          zu glühen, beispielsweise ein glühendes Stück Stahl.
        - **Lumineszenz:** Licht entsteht ohne hohe Temperaturen.
          Man spricht deshalb auch von *kaltem Leuchten*.
          
        Zur Lumineszenz gehört auch die **Fluoreszenz**.

        Dabei nimmt ein Stoff Energie auf, beispielsweise durch UV-Licht,
        und gibt sie nahezu unmittelbar als sichtbares Licht wieder ab.

        Anders als beim Glühen muss der Stoff dafür nicht heiss werden.
        """)


        st.subheader("Warum ist Licht im Dunkeln so besonders?")

        st.write("""
        Weil der **Kontrast** entscheidend ist!

        Genau das nutzen wir in der zerstörungsfreien Prüfung bei der
        fluoreszierenden **Eindringprüfung (PT)** und
        **Magnetpulverprüfung (MT)**.

        Unter UV-A-Strahlung leuchten die fluoreszierenden Prüfmittel.
        Vor einem dunklen Hintergrund werden selbst sehr feine
        Fehleranzeigen gut sichtbar.
        """)

        st.divider()

        st.subheader("🔴 Das Geheimnis von Rudolfs roter Nase")

        st.write("""
        Rudolfs Nase leuchtet bekanntlich rot.
        Aber wie macht er das eigentlich?
       
        Drei wissenschaftliche Thesen dazu:

        - 🔥 **Temperaturstrahlung**
          Dann müsste seine Nase mehrere Hundert Grad heiss sein. Autsch!

        - ✨ **Fluoreszenz**
          Dann bräuchte er eine geeignete Anregungsquelle.

        - 🪲 **Biolumineszenz**
          Vielleicht hat Rudolf ein paar Gene mit einem Glühwürmchen gemeinsam?
        """)

    #endregion 10

    # region 11

    elif tag == 11:  # Datum der Weihnachtsfeier anpassen

        st.header("💥 Kavitation: Wenn Bläschen zerstörerisch werden 🫧")

        st.subheader("Wie entsteht Kavitation?")

        st.write("""
            Kavitation entsteht in Flüssigkeiten, wenn der lokale Druck
            unter den Dampfdruck der Flüssigkeit fällt.

            1. **Druckabfall:** Es bilden sich kleine Dampfblasen.
            2. **Druckanstieg:** Die Dampfblasen kollabieren schlagartig.
            3. **Werkstoffschädigung:** Druckstösse und Mikrostrahlen
               können die Werkstoffoberfläche beschädigen.
            """)

        st.subheader("Wie sieht Kavitation aus?")

        st.write("""
                Wiederholte Blasenimplosionen können zu Materialabtrag
                und kraterartigen Vertiefungen führen.
                """)



        st.subheader("Welche Komponenten sind besonders gefährdet?")

        st.write("""
            Besonders gefährdet sind Bereiche mit hohen
            Strömungsgeschwindigkeiten und starken Druckänderungen.

            - **Pumpen:** Laufräder, insbesondere im Eintrittsbereich
            - **Armaturen:** Ventilsitze und Drosselstellen
            """)

        st.subheader("Welche Werkstoffe sind anfällig?")

        st.write("""
            Grundsätzlich können alle Werkstoffe durch Kavitation
            geschädigt werden. Die Beständigkeit ist jedoch unterschiedlich.

            - **Grauguss:** Häufig geringe Kavitationsbeständigkeit
            - **Unlegierte und niedriglegierte Stähle:** Materialabtrag möglich
            - **Rostfreie Stähle:** Je nach Gefüge und Festigkeit
              teilweise höhere Beständigkeit
            """)

        st.info("""
        Kavitation ist der Eintrag A03 im Katalog der Alterungsmechanismen (KATAM) und wird der Gruppe Verschleiss und Abrieb zugeordnet. 
        """
        )

        st.divider()

        st.subheader("🥂 Heute ist Weihnachtsfeier!")

        st.write("""
            Es darf also angestossen ewrden! 🍾🎄

            Beim Sekt entstehen ebenfalls unzählige kleine Bläschen.

            **Aber Vorsicht: Nicht verwechseln!**

            Die Bläschen im Sekt bestehen überwiegend aus CO₂
            und sind keine Kavitationsblasen.

            Und sollte morgen früh der Kopf etwas brummen ...
            """)

        st.success("""
            **Dann handelt es sich vermutlich um einen Kater
            und nicht um Kavitation!**

            Zwei völlig unterschiedliche Schädigungsmechanismen,
            die aber beide Spuren hinterlassen können! 😂 
            """)

    # endregion 11

    # region 12
    elif tag == 12:
        st.header("🎁 Geschenke")

        st.write("""
           Weil Wochenende ist, gibt es heute keine Wissenschaft, keine Werkstoffe und keine Weiterbildung.

           Vielleicht nutzt ihr das Wochenende um noch Weihnachtsgeschenke zu besorgen? 
           
           Dann ist dieses Lied genau das richtige.🎶
           


           **Geschenke, Geschenke, Geschenke** 🎁🎁🎁:
           """)

        st.video("https://www.youtube.com/watch?v=dJUG97zUTg8&list=RDdJUG97zUTg8&start_radio=1")

    # endregion 12

    # region 13
    elif tag == 13:
        st.header("🕯️🕯️🕯️ Dritter Advent")

        st.write("""
           Heute gibt es einen Podcast für euch:
           """)

        st.video("https://www.youtube.com/watch?v=dIFW-VokgqU")

    # endregion 13

    # region 14
    elif tag == 14:
        st.header("Vorsicht, Fressgefahr!")

        st.subheader("Adhäsiver Verschleiss (KATAM A05)")

        st.write("""
        Wenn zwei metallische Oberflächen unter Druck
        aufeinander gleiten, können an mikroskopisch kleinen
        Kontaktstellen lokale Verschweissungen entstehen.

        Bei weiterer Bewegung werden diese Verbindungen
        wieder aufgerissen. Dabei kann Material übertragen
        oder herausgerissen werden.

        **Das nennt man adhäsiven Verschleiss.**
        
        **Besonders kritisch:**
        Hohe Flächenpressung, ungünstige Werkstoffpaarungen
        und unzureichende Schmierung.
        """)

        st.info("""
        Weitet sich dieser Mechanismus unter grosser
        Flächenpressung auf **makroskopische Bereiche** aus,
        spricht man auch von **Fressen** oder Reibverschweissung.
        """)

        st.divider()

        st.subheader("🎄 Achtung, kritische Jahreszeit!")

        st.write("""
        Ein bisschen Naschen in der Adventszeit?
        Völlig in Ordnung! 🍪

        **Aber Vorsicht, wenn sich das Ganze
        auf makroskopische Bereiche ausdehnt!** 😱
        """)

    # endregion 14

    # region 15
    elif tag == 15:
        st.header("🔊 Schall Poesie")

        st.markdown("""
        Heute gibt es zwei kleine kleine Limericks über die Herausforderungen
        der Ultraschallprüfung und die Bedeutung der Qualifizierung.

        ---


        Ein Riss in der Naht, winzig klein,  
        der wollte partout unsichtbar sein.  
        Er streute den Schall,  
        versteckte sich überall,  
        doch eins der Echos fing ihn doch noch ein!

        ---

        Eine Prüfperson versprach Stein und Bein:  
        „Mein Ultraschall findet jeden Riss, gross und klein!“  
        Doch beim Qualifizieren:  
        muss man dann demonstrieren.
        So einfach kann Prüfen nicht sein!
        """)

        st.info("""

        Eine zerstörungsfreie Prüfung ist nur dann aussagekräftig,
        wenn wir wissen, **was das Prüfverfahren unter den gegebenen
        Bedingungen zuverlässig nachweisen kann.**

        Genau deshalb werden ZfP-Prüfsysteme qualifiziert.

        **Denn: Nicht gefunden heisst nicht automatisch nicht vorhanden!**
        """)

    # endregion 15

    # region 16
    elif tag == 16:
        st.header("🎄 Kristallographie am Weihnachtsbaum")

        st.image("bild16.png", use_container_width=True)

        st.write(
            "Auch Atome mögen Ordnung. Aber nicht alle bevorzugen "
            "dieselbe Anordnung. Und das hat Folgen für die "
            "Eigenschaften unserer Werkstoffe!"
        )

        st.markdown("### Kubisch raumzentriert (krz)")

        st.write(
            "Ferritische Stähle besitzen ein krz-Gitter: "
            "Atome an den acht Würfelecken und eines im Zentrum."
        )

        st.markdown("### Kubisch flächenzentriert (kfz)")

        st.write(
            "Austenitische Stähle besitzen ein kfz-Gitter: "
            "Atome an den acht Würfelecken und jeweils eines "
            "in der Mitte der sechs Würfelflächen."
        )

        st.markdown("### Schon gewusst?")

        st.write(
            "Die Kristallstruktur beeinflusst, wie leicht sich "
            "Versetzungen bewegen können und damit, wie gut "
            "sich ein Werkstoff plastisch verformen lässt."
            "Kfz und krz besitzen beide zahlreiche Gleitsysteme. "
            "Entscheidend ist aber nicht nur deren Anzahl, "
            "sondern wie leicht sie aktiviert werden können.\n\n"
        )

        st.info("Viel Spass beim Schmücken.")
    # endregion 16

    # region 17
    elif tag == 17:
        st.header("🚨 MeteoKATAM: Erhebliche Korrosionsgefahr!")

        st.caption("""
        Korrosionsbulletin vom 17. Dezember 2026
        | Fachstelle für metallurgische Wettergefahren
        """)

        st.error("""
        🔴 **GEFAHRENSTUFE 4 von 5 – GROSS**

        Gebietsweise erhebliche Taupunktkorrosionsgefahr!
        
        **Besonders in den Regionen Döttingen, Däniken und Leibstadt erhöhte Gefahr!**
        """)

        st.subheader("⚠️ Aktuelle Gefahrenlage")

        st.write("""
        Warme, feuchte Luftmassen treffen auf kalte Bauteiloberflächen.
        Verbreitet ist mit Taupunktunterschreitungen und lokaler
        Kondenswasserbildung zu rechnen.

        
        """)

        st.subheader("⚠️ Besonders gefährdete Gebiete")

        st.markdown("""
        - **Unlegierte und niedriglegierte Stähle:**
          Erhöhte Rostgefahr auf ungeschützten Oberflächen.
        - **Austenitische CrNi-Stähle:**
          Bei Chloridablagerungen erhöhte Gefahr lokaler Korrosion.
        - **Kältebrücken und schlecht belüftete Bereiche:**
          Erhöhte Wahrscheinlichkeit von Kondenswasserbildung.
        """)

        st.subheader("Erwartete Schadensereignisse")

        st.write("""
        Es muss mit flächiger Korrosion und örtlichen
        Korrosionsangriffen gerechnet werden.

        Bei ungünstiger Kombination von Werkstoff, korrosivem
        Medium und Zugspannungen sind auch
        **Spannungsrisskorrosionsereignisse** möglich.
        """)

        st.subheader("🛡️ Verhaltensempfehlungen")

        st.markdown("""
        - Ungeschützte Stahloberflächen schützen.
        - Taupunktunterschreitungen durch geeignete Klimatisierung vermeiden.
        - Chloridablagerungen entfernen.
        - Gefährdete Bauteile regelmässig kontrollieren.
        """)

        st.divider()

        st.subheader("🔭 Prognose für die Weihnachtsfeiertage")

        st.warning("""
        **Keine wesentliche Entspannung der Korrosionslage in Sicht!**

        Während Schneemänner zunehmend an Substanz verlieren,
        droht dasselbe auch ungeschützten Stahloberflächen. ☃️
        """)

        st.divider()

        st.info("""
        💡 **Hintergrundwissen: Taupunktkorrosion (KATAM ZK01)**

        Taupunktkorrosion entsteht, wenn Wasserdampf an ausreichend
        kalten Metalloberflächen kondensiert.

        Der entstehende Feuchtigkeitsfilm ermöglicht bei Anwesenheit
        von Sauerstoff oder korrosiven Verunreinigungen
        elektrochemische Reaktionen, sprich Korrosion.

        **Auch bei schönstem Wetter kann auf
        Metalloberflächen Korrosionsgefahr herrschen!**
        """)
    # endregion 17

    # region 18
    elif tag == 18:
        st.header("Vorsicht Ferien!")

        st.write(
            "Endlich Weihnachtsferien!"
        )

        st.markdown("**Doch kaum ist der Leistungsbetrieb beendet, geht es los:**")

        st.markdown("""
        🤧 Die Erkältung meldet sich.

        🤕 Der Rücken zwickt.

        🥱 Die Müdigkeit schlägt zu.
        """)

        st.write(
            "Offenbar hat der menschliche Körper seine ganz eigene "
            "Stillstandsproblematik!"
        )

        st.markdown("### Und im Kraftwerk?")

        st.write(
            "Auch dort können während eines Stillstands plötzlich "
            "Probleme auftreten, die im Leistungsbetrieb keine "
            "Rolle gespielt haben."
        )

        st.markdown("**Stillstandskorrosion (KATAM ZK02)**")

        st.markdown("""
        Während eines Anlagenstillstands können sich die Bedingungen verändern:

        - **Temperatur:** Das Medium wird kälter.
        - **Sauerstoff:** Beim Öffnen von Systemen kann Luftsauerstoff eindringen.
        - **Stagnation:** Medien stehen still und örtlich können ungünstige Bedingungen entstehen.

        Die Folge können lokale Korrosionsangriffe sein,
        insbesondere Loch- und Muldenkorrosion, Mikrobiologische Korrosion oder Spaltkorrosion.
        """)

        st.info(
            "**Stillstand bedeutet nicht Stillstand der Korrosion!**\n\n"
            "Deshalb brauchen Komponenten auch während eines Anlagenstillstands "
            "geeignete Schutzmassnahmen, beispielsweise Nass-, Trocken- "
            "oder chemische Konservierung."
        )

        st.markdown("### Was hilft gegen die Stillstandswehwehchen?")

        st.write(
            "**Beim Menschen:** Ein lockerer Spaziergang, Erholung und ein "
            "funktionierendes Immunsystem."
        )

        st.write(
            "**Bei der Anlage:** Geeignete Konservierung, kontrollierte "
            "Umgebungsbedingungen und, wo sinnvoll und vorgesehen, "
            "regelmässige Funktionstests."
        )

        st.success(
            "In diesem Sinne: Ganz schöne Ferien. \n\n"
            "Aber Vorsicht: Wer rastet, der rostet!"
        )

    #endregion 18

    # region 19
    elif tag == 19:
        st.header("Mehr Podcasts")

        st.write("""
           Heute gibt es nochmal einen Podcast für euch:
           
           Der Montan Talk aus Leoben. 
           
           Besonders Episode 3 zu Nickel-Basis Legierungen könnte euch gefallen. 
           """)

        st.markdown("[🎧 Hier geht's zum Podcast](https://www.montantalk.at/montan-werkstoff-talk/)")

    # endregion 19

    # region 20
    elif tag == 20:
        st.header("Lost in the Light 🕯️🕯️🕯️🕯️")

        st.write("Vier Kerzen brennen. Weihnachten ist ganz nah.")

        st.markdown("**Musik an und in Stimmung kommen.**")

        st.markdown("🎶 Für euch heute **Bahamas** mit **Lost in the Light**")

        st.video("https://www.youtube.com/watch?v=jPJNt1eTVNY&list=RDjPJNt1eTVNY&start_radio=1")

        st.success("Einen wunderschönen 4. Advent! ✨")

    # endregion 20

    # region 21
    elif tag == 21:
        st.header("🥱 Der perfekte Moment ... wird heut verpennt")

        st.write(
            "Es ist wieder soweit. "
            "Der kürzeste Tag des Jahres. "
            "Kaum Tageslicht "                                               
            "und es fällt schwer die Augen aufzuhalten."
        )

        st.markdown("**Sogar die Werkstoffe sind müde!**")

        st.write(
            "Im KATAM finden sich gleich fünf Ermüdungsphänomene. "
            "Und jedes hat seine ganz eigenen Sorgen. "
            "Aber was hilft gegen die Müdigkeit?"
        )

        st.markdown("""
        - **E01 – Kolben- und Rotationsmaschinen:** Ständiges Drehen und Schwingen macht müde.

          **Abhilfe:** Unwuchten beseitigen, Schwingungen reduzieren.

        - **E02 – Betriebstransienten:** Immer dieses An- und Abfahren!

          **Abhilfe:** Temperatur- und Druckänderungen möglichst schonend gestalten und Lastwechsel begrenzen.

        - **E03 – Temperaturschichtung:** Oben warm, unten kalt. Das hält doch keiner aus!

          **Abhilfe:** Wechselnde thermische Spannungen reduzieren.

        - **E04 – Strömungsvibrationen:** Wenn das Wasser einfach keine Ruhe gibt.

          **Abhilfe:** Strömungsanregungen und Resonanzen vermeiden.

        - **E05 – Hertzsche Flächenpressung:** Ständig unter Druck. Und das immer wieder!

          **Abhilfe:** Kontaktspannungen reduzieren, geeignete Schmierung sicherstellen.
        """)

        st.info(
            "💡 **Wusstet ihr schon:**\n\n"
            "Werkstoffe ermüden nicht einfach durch lange Betriebszeiten, "
            "sondern durch **wiederholte Beanspruchungen**.\n\n"
            "Selbst Spannungen unterhalb der Streckgrenze können "
            "bei ausreichend vielen Lastwechseln zu Ermüdungsrissen führen."
        )

        st.write(
            "**Bei Menschen hilft Ausschlafen oder auch eine Tasse Kaffee. "
            "Bei Werkstoffen leider nicht!**"
        )

        st.write(
            "Denn ein einmal entstandener Ermüdungsriss "
            "verschwindet auch durch eine Ruhepause nicht."
        )

        st.success(
            "**Mein Tipp:**\n\n"
            "Geht doch einfach mal früh ins Bett, um 16:38 Uhr geht heute eh schon die Sonne unter. 😴"
        )

        st.markdown("🎶 Max Raabe brings auf den Punkt:")

        st.video("https://www.youtube.com/watch?v=m_Pvo5veOss&list=RDm_Pvo5veOss&start_radio=1")

    # endregion 21


    else:

        st.info(
            "Hier wartet bald eine Überraschung! 🎄"
        )

    if st.button("Schliessen"):

        st.session_state.tag = None
        st.rerun()



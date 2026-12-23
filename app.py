import streamlit as st
import time

# --- SEITEN-KONFIGURATION ---
st.set_page_config(
    page_title="Fallakte: Weihnachten 2026",
    page_icon="🕵️‍♀️",
    layout="centered"
)

# --- CUSTOM CSS: HOHER KONTRAST & GUTE LESBARKEIT ---
st.markdown("""
    <style>
    /* Hintergrund der gesamten App */
    .stApp {
        background-color: #111827;
        color: #F9FAFB;
    }
    
    /* Standard-Texte und Labels hell machen */
    p, label, .stMarkdown, .stCaption {
        color: #F3F4F6 !important;
    }

    /* Die Rätsel-Box mit starkem Kontrast */
    .clue-box {
        background-color: #1F2937;
        color: #FFFFFF;
        border-left: 6px solid #FBBF24;
        border-top: 1px solid #374151;
        border-right: 1px solid #374151;
        border-bottom: 1px solid #374151;
        padding: 24px;
        border-radius: 10px;
        margin-top: 15px;
        margin-bottom: 24px;
        font-size: 1.1em;
        line-height: 1.65;
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.5);
    }

    /* Goldene Überschrift in der Box */
    .gold-title {
        color: #FBBF24;
        font-size: 1.25em;
        font-weight: bold;
        letter-spacing: 0.5px;
        margin-bottom: 10px;
    }

    /* Eingabefeld: Helles Feld mit dunkler Schrift für maximale Lesbarkeit */
    .stTextInput input {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        border: 2px solid #FBBF24 !important;
        border-radius: 8px !important;
        font-size: 1.05em !important;
        padding: 10px 12px !important;
    }

    /* Platzhalter-Text im Eingabefeld */
    .stTextInput input::placeholder {
        color: #6B7280 !important;
    }

    /* Label über dem Eingabefeld */
    .stTextInput label {
        color: #FBBF24 !important;
        font-weight: bold !important;
        font-size: 1.05em !important;
    }

    /* Button: Kräftiges Gold mit dunkler Schrift */
    .stButton > button, .stFormSubmitButton > button {
        background-color: #FBBF24 !important;
        color: #111827 !important;
        font-weight: bold !important;
        font-size: 1.1em !important;
        border: none !important;
        border-radius: 8px !important;
        width: 100%;
        padding: 12px !important;
        transition: background-color 0.2s ease;
    }

    .stButton > button:hover, .stFormSubmitButton > button:hover {
        background-color: #FCD34D !important;
        color: #000000 !important;
    }

    /* Fortschrittsbalken */
    .stProgress > div > div > div > div {
        background-color: #FBBF24;
    }
    </style>
""", unsafe_allow_html=True)

# --- DATEN FÜR DIE 4 STATIONEN ---
stufen = [
    {
        "titel": "Fallakte #1: Das pausierte Briefing",
        "text": (
            "„Frohe Weihnachten, Frau Detektivin! Bevor du die Perspektive wechselst, "
            "suchst du im Haus den einzigen Ort, an dem die Zeit kapitulieren muss.<br><br>"
            "In deinem Job hat man für Dinge, die gerade nicht aktiv sind, aber nicht "
            "entsorgt werden dürfen, eine eigene Ablage – eine Art Zwischenlager, das "
            "einen festen Aggregatzustand im Namen trägt.<br><br>"
            "Geh dorthin, wo es weder gestern noch morgen gibt, sondern nur das ewige....."
        ),
        "frage": "Welcher Ort ist gesucht?",
        "loesungen": [
            "tiefkühler", "tiefkuehler", "tiefkühlschrank", "tiefkuehlschrank",
            "gefrierschrank", "gefriertruhe", "eis", "kühlschrank", "kuehlschrank"
        ],
        "hinweis": "Tipp: Ein Wort, z. B. das Gerät, in dem Dinge eingefroren werden."
    },
    {
        "titel": "Fallakte #2: Die stumme Leinwand",
        "text": (
            "Gut kombiniert – du bleibst eiskalt! Jetzt führt dich die Spur in ein "
            "Hoheitsgebiet, das offiziell mir gehört (und das du wahrscheinlich nur "
            "freiwillig betrittst, wenn du etwas suchst).<br><br>"
            "Dort findest du ein Wesen mit nur einem riesigen Auge aus Glas. Es hat "
            "keine eigenen Gedanken, doch auf Knopfdruck erfindet es ganze Welten.<br><br>"
            "Deine nächste Spur versteckt sich im toten Winkel dieses stummen Beobachters."
        ),
        "frage": "Welches Gerät ist gesucht?",
        "loesungen": ["fernseher", "tv", "bildschirm", "fernseher im mancave", "mancave"],
        "hinweis": "Tipp: Ein Wort – das große Gerät im Mancave."
    },
    {
        "titel": "Fallakte #3: Der Wächter aus zweiter Hand",
        "text": (
            "Die Luft wird dünner – im wahrsten Sinne des Wortes. Verlass die vier Wände, "
            "aber bleib auf unserem Grund und Boden.<br><br>"
            "Suche einen stummen Zeugen, der früher einmal nach oben gewachsen ist, bevor "
            "er umfunktioniert wurde. Heute liegt er flach, hat einen schweren Deckel und "
            "hütet das, was man drinnen nicht braucht. Ein Griff genügt, um sein Geheimnis "
            "zu lüften."
        ),
        "frage": "Welcher Gegenstand draußen ist gesucht?",
        "loesungen": ["holztruhe", "truhe", "kiste", "holzkiste", "terrasse", "gartenbox", "box"],
        "hinweis": "Tipp: Ein Wort – woraus besteht sie und was ist es?"
    },
    {
        "titel": "Fallakte #4: Das Finale – Ziel im Blick",
        "text": (
            "Meisterhaft! Die letzte Etappe führt zurück ins Warme. Die Lösung trägt eine "
            "Person bei sich, deren Vorname aus dem Altgriechischen stammt – und exakt das "
            "Gegenteil von dem beschreibt, was im ersten Versteck herrschte.<br><br>"
            "Finde ihr mobiles Hauptquartier für kleine und große Expeditionen. Darin wartet "
            "ein Perspektivwechsel auf die Stadt, in der du jeden Tag Gutes tust."
        ),
        "frage": "Wer (oder welches Gepäckstück) hält die Lösung bereit?",
        "loesungen": ["zoé", "zoe", "rucksack", "rucksack zoé", "rucksack zoe", "zoés rucksack", "zoes rucksack"],
        "hinweis": "Tipp: Der Vorname unserer Tochter oder ihr treuester Begleiter für unterwegs."
    }
]

# --- SESSION STATE INITIALISIEREN ---
if "stufe" not in st.session_state:
    st.session_state.stufe = 0

# --- KOPFZEILE ---
st.markdown("<h1 style='text-align: center; color: #FFFFFF;'>🕵️‍♀️ Geheime Weihnachts-Akte</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #D1D5DB; font-size: 1.05em;'>Spezialauftrag für die beste Detektivin</p>", unsafe_allow_html=True)

# Fortschrittsbalken
fortschritt = st.session_state.stufe / len(stufen)
st.progress(fortschritt)
st.caption(f"Fortschritt: {st.session_state.stufe} von {len(stufen)} Fallakten gelöst")

# --- HAUPTLOGIK ---
if st.session_state.stufe < len(stufen):
    aktuelle = stufen[st.session_state.stufe]
    
    st.markdown(
        f"<div class='clue-box'><div class='gold-title'>{aktuelle['titel']}</div>{aktuelle['text']}</div>",
        unsafe_allow_html=True
    )
    
    with st.form(key=f"form_{st.session_state.stufe}", clear_on_submit=True):
        eingabe = st.text_input(aktuelle["frage"], placeholder="Lösungswort hier eingeben...")
        submitted = st.form_submit_button("Lösung prüfen 🔍")
        
        if submitted:
            clean_eingabe = eingabe.strip().lower()
            if clean_eingabe in aktuelle["loesungen"]:
                st.success("✅ Richtig kombiniert! Nächste Fallakte wird entschlüsselt...")
                time.sleep(1.5)
                st.session_state.stufe += 1
                st.rerun()
            else:
                st.error("❌ Noch nicht ganz richtig – schau noch einmal genau hin!")
                st.info(aktuelle["hinweis"])

else:
    # --- FINALE ---
    st.snow()
    st.markdown("""
        <div class='clue-box' style='text-align: center; border-left: 1px solid #FBBF24; border: 3px solid #FBBF24;'>
            <h2 style='color: #FBBF24;'>🎉 Fall gelöst! 🎉</h2>
            <p style='font-size: 1.2em; color: #FFFFFF;'>
                Schnapp dir jetzt den <strong>Rucksack von Zoé</strong>!<br><br>
                Darin wartet dein Weihnachtsgeschenk:<br>
                <strong style='color: #FBBF24; font-size: 1.4em;'>Eine Ballonfahrt über die Stadt Bern! 🎈</strong>
            </p>
            <p style='margin-top: 20px; color: #D1D5DB;'>
                Frohe Weihnachten, mein Schatz! Bereit für den Abflug?
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("Nochmal von vorne starten"):
        st.session_state.stufe = 0
        st.rerun()

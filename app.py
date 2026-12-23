import streamlit as st
import time

# --- SEITEN-KONFIGURATION ---
st.set_page_config(
    page_title="Fallakte: Weihnachten 2026",
    page_icon="🕵️‍♀️",
    layout="centered"
)

# --- CUSTOM CSS FÜR COOLES DETEKTIV-DESIGN ---
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #f0f2f6;
    }
    .clue-box {
        background-color: #1c212b;
        border-left: 5px solid #d4af37;
        padding: 20px;
        border-radius: 8px;
        margin-top: 15px;
        margin-bottom: 20px;
        font-size: 1.05em;
        line-height: 1.6;
        box-shadow: 0 4px 12px rgba(0,0,0,0.4);
    }
    .gold-title {
        color: #d4af37;
        font-weight: bold;
        letter-spacing: 1px;
    }
    .stTextInput input {
        background-color: #161b22;
        color: #ffffff;
        border: 1px solid #d4af37;
        border-radius: 5px;
    }
    .stButton>button {
        background-color: #d4af37;
        color: #0e1117;
        font-weight: bold;
        border: none;
        border-radius: 5px;
        width: 100%;
        padding: 10px;
    }
    .stButton>button:hover {
        background-color: #f0c850;
        color: #0e1117;
    }
    </style>
""", unsafe_allow_html=True)

# --- DATEN FÜR DIE 4 STATIONEN ---
stufen = [
    {
        "titel": "Fallakte #1: Das pausierte Briefing",
        "text": (
            "Frohe Weihnachten, Frau Detektivin! Bevor du die Perspektive wechselst, "
            "suchst du im Haus den einzigen Ort, an dem die Zeit kapitulieren muss.<br><br>"
            "In deinem Job hat man für Dinge, die gerade nicht aktiv sind, aber nicht "
            "entsorgt werden dürfen, eine eigene Ablage – eine Art Zwischenlager, das "
            "einen festen Aggregatzustand im Namen trägt.<br><br>"
            "Geh dorthin, wo es weder gestern noch morgen gibt, sondern nur das ewige "
            "Jetzt hinter einer dichten Tür."
        ),
        "frage": "Welcher Ort ist gesucht?",
        "loesungen": ["tiefkühler", "tiefkuehler", "tiefkühlschrank", "tiefkuehlschrank", "gefrierschrank", "gefriertruhe", "eis", "kühlschrank"],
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
st.markdown("<h1 style='text-align: center;'>🕵️‍♀️ Geheime Weihnachts-Akte</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #a0aec0;'>Spezialauftrag für die beste Detektivin</p>", unsafe_allow_html=True)

# Fortschrittsbalken
fortschritt = st.session_state.stufe / len(stufen)
st.progress(fortschritt)
st.caption(f"Fortschritt: {st.session_state.stufe} von {len(stufen)} Fallakten gelöst")

# --- HAUPTLOGIK ---
if st.session_state.stufe < len(stufen):
    aktuelle = stufen[st.session_state.stufe]
    
    st.markdown(f"<div class='clue-box'><div class='gold-title'>{aktuelle['titel']}</div><br>{aktuelle['text']}</div>", unsafe_allow_html=True)
    
    with st.form(key=f"form_{st.session_state.stufe}", clear_on_submit=True):
        eingabe = st.text_input(aktuelle["frage"], placeholder="Lösungswort eingeben...")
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
        <div class='clue-box' style='text-align: center; border-left: none; border: 2px solid #d4af37;'>
            <h2 style='color: #d4af37;'>🎉 Fall gelöst! 🎉</h2>
            <p style='font-size: 1.2em;'>
                Schnapp dir jetzt den <strong>Rucksack von Zoé</strong>!<br><br>
                Darin wartet dein Weihnachtsgeschenk:<br>
                <strong style='color: #d4af37; font-size: 1.4em;'>Eine Ballonfahrt über die Stadt Bern! 🎈</strong>
            </p>
            <p style='margin-top: 20px; color: #a0aec0;'>
                Frohe Weihnachten, mein Schatz! Bereit für den Abflug?
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("Nochmal von vorne starten"):
        st.session_state.stufe = 0
        st.rerun()

import streamlit as st

# Seiten-Konfiguration
st.set_page_config(page_title="Taschenrechner", page_icon="🧮", layout="centered")

# Styling
st.markdown("""
<style>
    /* Hintergrund */
    .stApp {
        background-color: #1a1a2e;
    }

    /* Titel */
    h1 {
        text-align: center;
        color: #e0e0e0;
        font-size: 48px !important;
        margin-bottom: 20px;
    }

    /* Anzeige */
    .anzeige {
        background: linear-gradient(135deg, #16213e, #0f3460);
        color: #00d4ff;
        font-size: 52px;
        text-align: right;
        padding: 30px 25px;
        border-radius: 20px;
        margin-bottom: 25px;
        border: 2px solid #00d4ff33;
        box-shadow: 0 0 30px #00d4ff33;
        min-height: 100px;
        word-break: break-all;
    }

    /* Alle Buttons */
    .stButton > button {
        width: 100%;
        height: 90px !important;
        font-size: 28px !important;
        font-weight: bold !important;
        border-radius: 15px !important;
        border: none !important;
        background-color: #16213e !important;
        color: #e0e0e0 !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3) !important;
        margin: 3px 0 !important;
    }

    /* Hover Effekt */
    .stButton > button:hover {
        transform: scale(1.05) !important;
        background-color: #0f3460 !important;
        color: #00d4ff !important;
        box-shadow: 0 6px 20px rgba(0, 212, 255, 0.3) !important;
    }

    /* Gleich Button */
    [data-testid="stHorizontalBlock"]:nth-child(5) .stButton:nth-child(3) > button {
        background: linear-gradient(135deg, #f0a500, #e67e00) !important;
        color: white !important;
    }

    /* Löschen Buttons */
    [data-testid="stHorizontalBlock"]:nth-child(6) .stButton > button {
        background: linear-gradient(135deg, #c0392b, #922b21) !important;
        color: white !important;
        height: 90px !important;
    }

    /* Operator Buttons */
    .stButton > button:has(span) {
        color: #00d4ff !important;
    }

    /* Spalten zentrieren */
    [data-testid="stHorizontalBlock"] {
        gap: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

# Titel
st.markdown("# 🧮 Taschenrechner")

# Zustand initialisieren
if "eingabe" not in st.session_state:
    st.session_state.eingabe = ""

# Anzeige
st.markdown(
    f'<div class="anzeige">{st.session_state.eingabe if st.session_state.eingabe else "0"}</div>',
    unsafe_allow_html=True
)

# Klick-Funktion
def klick(wert):
    aktuell = st.session_state.eingabe

    if wert == "C":
        st.session_state.eingabe = ""

    elif wert == "⌫":
        st.session_state.eingabe = aktuell[:-1]

    elif wert == "=":
        try:
            ausdruck = aktuell.replace("÷", "/").replace("×", "*")
            ergebnis = eval(ausdruck)
            if ergebnis == int(ergebnis):
                st.session_state.eingabe = str(int(ergebnis))
            else:
                st.session_state.eingabe = str(round(ergebnis, 10))
        except:
            st.session_state.eingabe = "❌ Fehler"

    else:
        if aktuell == "❌ Fehler":
            st.session_state.eingabe = ""
        st.session_state.eingabe += wert

# Button-Layout
buttons = [
    ["7", "8", "9", "÷"],
    ["4", "5", "6", "×"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["C", "⌫"]
]

# Buttons erstellen
for zeile in buttons:
    cols = st.columns(len(zeile))
    for i, wert in enumerate(zeile):
        cols[i].button(
            wert,
            use_container_width=True,
            on_click=klick,
            args=(wert,),
            key=f"btn_{zeile}_{i}"
        )

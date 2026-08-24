import streamlit as st

# Seiten-Konfiguration
st.set_page_config(page_title="Taschenrechner", layout="centered")

# Styling
st.markdown("""
<style>
    /* Hintergrund */
    .stApp {
        background-color: #2d0057;
        background: radial-gradient(ellipse at center, #4a0080, #1a0033);
        box-shadow: inset 0 0 100px #cc00ff44;
    }

    /* Titel */
    h1 {
        text-align: center;
        color: #39ff14 !important;
        font-size: 48px !important;
        margin-bottom: 20px;
        text-shadow: 0 0 20px #39ff14, 0 0 40px #39ff14;
    }

    /* Anzeige */
    .anzeige {
        background: linear-gradient(135deg, #2d0057, #4a0080);
        color: #00d4ff;
        font-size: 52px;
        text-align: right;
        padding: 30px 25px;
        border-radius: 20px;
        margin-bottom: 25px;
        border: 2px solid #cc00ff88;
        box-shadow: 0 0 30px #cc00ff88;
        min-height: 100px;
        word-break: break-all;
    }

    /* Standard Buttons */
    .stButton > button {
        width: 100%;
        height: 90px !important;
        font-size: 28px !important;
        font-weight: bold !important;
        border-radius: 15px !important;
        border: none !important;
        color: white !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3) !important;
        margin: 3px 0 !important;
    }

    /* Taste 7 */
    [data-testid="stHorizontalBlock"]:nth-child(3) .stButton:nth-child(1) > button {
        background: linear-gradient(135deg, #ff0080, #cc0066) !important;
        box-shadow: 0 0 15px #ff008088 !important;
    }
    /* Taste 8 */
    [data-testid="stHorizontalBlock"]:nth-child(3) .stButton:nth-child(2) > button {
        background: linear-gradient(135deg, #ff6600, #cc5200) !important;
        box-shadow: 0 0 15px #ff660088 !important;
    }
    /* Taste 9 */
    [data-testid="stHorizontalBlock"]:nth-child(3) .stButton:nth-child(3) > button {
        background: linear-gradient(135deg, #ffcc00, #cc9900) !important;
        box-shadow: 0 0 15px #ffcc0088 !important;
    }
    /* Taste ÷ */
    [data-testid="stHorizontalBlock"]:nth-child(3) .stButton:nth-child(4) > button {
        background: linear-gradient(135deg, #00d4ff, #0099cc) !important;
        box-shadow: 0 0 15px #00d4ff88 !important;
    }

    /* Taste 4 */
    [data-testid="stHorizontalBlock"]:nth-child(4) .stButton:nth-child(1) > button {
        background: linear-gradient(135deg, #cc00ff, #9900cc) !important;
        box-shadow: 0 0 15px #cc00ff88 !important;
    }
    /* Taste 5 */
    [data-testid="stHorizontalBlock"]:nth-child(4) .stButton:nth-child(2) > button {
        background: linear-gradient(135deg, #0066ff, #0044cc) !important;
        box-shadow: 0 0 15px #0066ff88 !important;
    }
    /* Taste 6 */
    [data-testid="stHorizontalBlock"]:nth-child(4) .stButton:nth-child(3) > button {
        background: linear-gradient(135deg, #00ff99, #00cc77) !important;
        box-shadow: 0 0 15px #00ff9988 !important;
    }
    /* Taste × */
    [data-testid="stHorizontalBlock"]:nth-child(4) .stButton:nth-child(4) > button {
        background: linear-gradient(135deg, #00d4ff, #0099cc) !important;
        box-shadow: 0 0 15px #00d4ff88 !important;
    }

    /* Taste 1 */
    [data-testid="stHorizontalBlock"]:nth-child(5) .stButton:nth-child(1) > button {
        background: linear-gradient(135deg, #ff3300, #cc2200) !important;
        box-shadow: 0 0 15px #ff330088 !important;
    }
    /* Taste 2 */
    [data-testid="stHorizontalBlock"]:nth-child(5) .stButton:nth-child(2) > button {
        background: linear-gradient(135deg, #ff9900, #cc7700) !important;
        box-shadow: 0 0 15px #ff990088 !important;
    }
    /* Taste 3 */
    [data-testid="stHorizontalBlock"]:nth-child(5) .stButton:nth-child(3) > button {
        background: linear-gradient(135deg, #39ff14, #28cc0f) !important;
        box-shadow: 0 0 15px #39ff1488 !important;
    }
    /* Taste - */
    [data-testid="stHorizontalBlock"]:nth-child(5) .stButton:nth-child(4) > button {
        background: linear-gradient(135deg, #00d4ff, #0099cc) !important;
        box-shadow: 0 0 15px #00d4ff88 !important;
    }

    /* Taste 0 */
    [data-testid="stHorizontalBlock"]:nth-child(6) .stButton:nth-child(1) > button {
        background: linear-gradient(135deg, #ff00ff, #cc00cc) !important;
        box-shadow: 0 0 15px #ff00ff88 !important;
    }
    /* Taste . */
    [data-testid="stHorizontalBlock"]:nth-child(6) .stButton:nth-child(2) > button {
        background: linear-gradient(135deg, #ffffff, #cccccc) !important;
        color: #1a0033 !important;
        box-shadow: 0 0 15px #ffffff88 !important;
    }
    /* Taste = */
    [data-testid="stHorizontalBlock"]:nth-child(6) .stButton:nth-child(3) > button {
        background: linear-gradient(135deg, #f0a500, #e67e00) !important;
        box-shadow: 0 0 15px #f0a50088 !important;
    }
    /* Taste + */
    [data-testid="stHorizontalBlock"]:nth-child(6) .stButton:nth-child(4) > button {
        background: linear-gradient(135deg, #00d4ff, #0099cc) !important;
        box-shadow: 0 0 15px #00d4ff88 !important;
    }

    /* Taste C */
    [data-testid="stHorizontalBlock"]:nth-child(7) .stButton:nth-child(1) > button {
        background: linear-gradient(135deg, #c0392b, #922b21) !important;
        box-shadow: 0 0 15px #c0392b88 !important;
    }
    /* Taste DEL */
    [data-testid="stHorizontalBlock"]:nth-child(7) .stButton:nth-child(2) > button {
        background: linear-gradient(135deg, #e74c3c, #c0392b) !important;
        box-shadow: 0 0 15px #e74c3c88 !important;
    }

    /* Hover Effekt */
    .stButton > button:hover {
        transform: scale(1.08) !important;
        filter: brightness(1.3) !important;
    }

    /* Spalten */
    [data-testid="stHorizontalBlock"] {
        gap: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

# Titel
st.markdown("# Taschenrechner")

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

    elif wert == "DEL":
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
            st.session_state.eingabe = "Fehler"

    else:
        if aktuell == "Fehler":
            st.session_state.eingabe = ""
        st.session_state.eingabe += wert

# Button-Layout
buttons = [
    ["7", "8", "9", "÷"],
    ["4", "5", "6", "×"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["C", "DEL"]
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

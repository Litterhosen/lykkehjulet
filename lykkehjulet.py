import streamlit as st
import random

# Sikker ordliste for at undgå 0-result errors
WORDS = ["KONTORHEST", "JAKKESÆT", "MINIMALISME", "SYSTEM", "ABSURDITET", "DIREKTØR", "REGNEARKSMODEL"]

def init_game():
    if 'word' not in st.session_state:
        st.session_state.word = random.choice(WORDS)
        st.session_state.guessed = set()
        st.session_state.players = [
            {"name": "Hest 1 🐴👔", "score": 0},
            {"name": "Hest 2 🐴💼", "score": 0},
            {"name": "Hest 3 🐴🎩", "score": 0}
        ]
        st.session_state.turn = 0
        st.session_state.message = "System initialiseret. Spillet er startet."
        st.session_state.guess_input = ""

def process_guess():
    guess = st.session_state.guess_input.upper().strip()
    st.session_state.guess_input = "" # Ryd inputfeltet

    if not guess or len(guess) > 1 or not guess.isalpha():
        st.session_state.message = "Fejl: Indtast præcis ét gyldigt bogstav."
        return

    if guess in st.session_state.guessed:
        st.session_state.message = f"Afvist: Bogstavet '{guess}' er allerede registreret."
        return

    st.session_state.guessed.add(guess)
    current_player = st.session_state.turn

    if guess in st.session_state.word:
        count = st.session_state.word.count(guess)
        points = count * 100
        st.session_state.players[current_player]["score"] += points
        st.session_state.message = f"Godkendt. {count} x '{guess}'. Deltager {current_player + 1} tildeles {points} point."
        
        # Tjek for komplet ord
        if all(c in st.session_state.guessed for c in st.session_state.word):
            st.session_state.message = f"Kørsel afsluttet. Ordet var {st.session_state.word}."
    else:
        st.session_state.message = f"Nul-resultat. '{guess}' findes ikke i datasættet."
        st.session_state.turn = (current_player + 1) % len(st.session_state.players)

def render_preview():
    """Genererer et preview af den aktuelle spiltilstand før ny input-processering."""
    display_word = " ".join([c if c in st.session_state.guessed else "_" for c in st.session_state.word])
    st.markdown(f"## {display_word}")

def main():
    st.set_page_config(page_title="Corporate Equine Word Game", layout="centered")
    init_game()

    st.title("Lykkehjul: Heste i Jakkesæt")

    render_preview()

    st.divider()

    # Visning af deltagere
    cols = st.columns(3)
    for i, p in enumerate(st.session_state.players):
        with cols[i]:
            if i == st.session_state.turn:
                st.markdown(f"### 👉 **{p['name']}**")
            else:
                st.markdown(f"### {p['name']}")
            st.write(f"Point: {p['score']}")

    st.divider()
    st.info(st.session_state.message)

    # Input og Batch Reset kontrol
    if not all(c in st.session_state.guessed for c in st.session_state.word):
        st.text_input("Gæt et bogstav (tryk Enter for at eksekvere):", key="guess_input", on_change=process_guess)
    else:
        if st.button("Start ny kørsel (Batch Reset)"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    main()

import streamlit as st
import random

st.set_page_config(page_title="Golu Number Guessing Game", page_icon="🎯")

st.title("🎯 Golu Number Guessing Game")
st.write("Computer ne 1 se 100 ke beech ek number socha hai. Guess karo!")

# Session state me number aur attempts store karna
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0

guess = st.number_input(
    "Enter your number:",
    min_value=1,
    max_value=100,
    step=1
)

if st.button("Check"):
    st.session_state.attempts += 1

    if guess < st.session_state.number:
        st.warning("Too low ⬇️")
    elif guess > st.session_state.number:
        st.warning("Too high ⬆️")
    else:
        st.success(f"🎉 Golu won! You guessed it in {st.session_state.attempts} attempts.")

        if st.button("Play Again"):
            st.session_state.number = random.randint(1, 100)
            st.session_state.attempts = 0

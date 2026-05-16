import streamlit as st
import random
from PIL import Image

# Title
st.title("✊ Rock Paper Scissors Game")

# Choices
choices = ["rock", "paper", "scissors"]

# Load images
rock_image = Image.open("rock.png")
paper_image = Image.open("paper_png.png")
scissors_image = Image.open("scissors_png.png")

# Store images in dictionary
dict_images = {
    "rock": rock_image,
    "paper": paper_image,
    "scissors": scissors_image
}

# User selection
user_choice = st.radio(
    "CHOOSE YOUR WEAPON:",
    choices,
    horizontal=True
)

# Play button
if st.button("PLAY GAME! 🎮"):

    # Computer choice
    computer_choice = random.choice(choices)

    # Create side-by-side columns
    col1, col2 = st.columns(2)

    # User section
    with col1:
        st.subheader("🧑 YOU")
        st.image(dict_images[user_choice], width=250)
        st.success(user_choice.upper())

    # Computer section
    with col2:
        st.subheader("💻 COMPUTER")
        st.image(dict_images[computer_choice], width=250)
        st.error(computer_choice.upper())

    st.divider()

    # Game logic
    if user_choice == computer_choice:

        st.subheader("🤝 IT'S A TIE!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):

        st.subheader("🎉 YOU WON!")
        st.balloons()
        st.success("CONGRATS! 🏆")

    else:

        st.subheader("💔 GAME OVER 😢")
        st.subheader("BETTER LUCK NEXT TIME!")
        st.warning("Don't give up! Try again! 💪")
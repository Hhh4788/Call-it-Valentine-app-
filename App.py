import streamlit as st
import random

# Set page title and icon
st.set_page_config(page_title="A Special Message", page_icon="💖")

# Custom CSS to make it look pretty
st.markdown("""
    <style>
    .main {
        background-color: #fff0f5;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        height: 3em;
        background-color: #ff4b4b;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("💖 Hey! I have a question for you...")

# Use session state to track if they said yes
if 'choice' not in st.session_state:
    st.session_state.choice = None

if st.session_state.choice is None:
    st.write("I've been calculating the logic (like a SSTF algorithm!) and the results are in...")
    st.header("Will you be my Valentine? 🌹")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("YES! 😍"):
            st.session_state.choice = "yes"
            st.rerun()

    with col2:
        if st.button("No 😢"):
            st.error("Error 404: Option Not Found. Please try the other button! 😉")
            st.balloons()

# What happens when they click YES
if st.session_state.choice == "yes":
    st.balloons()
    st.snow()
    st.header("Yay! Best decision ever! ✨")
    st.write("Our compatibility score is 100%. See you on the 14th!")
    
    # Adding a touch of your interests
    st.write("---")
    st.info("Now playing: Your favorite K-pop playlist 🎵")
    st.caption("Logic processed successfully. No head-movement errors found.")

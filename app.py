
import streamlit as st

st.set_page_config(
    page_title="Free Fire Guru",
    page_icon="🔥"
)

st.title("🔥 Free Fire Guru")
st.caption("Your Free Fire Gaming Assistant")

def get_response(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello, Gamer! 🔥 Welcome to Free Fire Guru. How can I help you?"

    elif "sensitivity" in message:
        return "For better sensitivity, tell me your phone model and RAM. I can suggest starting settings!"

    elif "headshot" in message:
        return "For better headshots, practice drag shots, keep your crosshair near the enemy's head and adjust your sensitivity."

    elif "best character" in message:
        return "The best character depends on your playing style. Do you prefer rushing, sniping or supporting?"

    elif "clash squad" in message or "cs rank" in message:
        return "For CS Rank, communicate with your team, use cover, manage your money and choose weapons wisely."

    elif "rank push" in message:
        return "For rank pushing, play with a good squad, avoid unnecessary fights and focus on survival."

    elif "best gun" in message or "weapon" in message:
        return "Choose your weapon according to your playstyle. Practice with ARs, SMGs and shotguns to find your best match."

    elif "thank" in message:
        return "You're welcome, Gamer! Booyah! 🔥"

    elif "bye" in message:
        return "Goodbye, Gamer! See you on the battlefield! 👋"

    else:
        return "Sorry, I don't know that answer yet. Try asking about sensitivity, headshots, characters, weapons or rank push."

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask your Free Fire question...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    reply = get_response(user_input)

    with st.chat_message("assistant"):
        st.write(reply)

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()



import streamlit as st

st.set_page_config(
    page_title="Free Fire Guru AI",
    page_icon="🔥",
    layout="centered"
)

# Website heading
st.title("🔥 FREE FIRE GURU AI")
st.subheader("Your Personal Free Fire Gaming Assistant")

st.markdown(
    "Welcome to Free Fire Guru! 🎮 "
    "Ask anything about Free Fire."
)

st.info(
    "Get help with sensitivity, headshots, "
    "characters, weapons, rank push and strategies!"
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User question
question = st.chat_input(
    "Ask your Free Fire question..."
)

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    answer = (
        "🔥 Welcome to Free Fire Guru AI!\n\n"
        "Your AI gaming brain is coming soon. "
        "I'll help you with sensitivity, headshots, "
        "character combinations, weapons and rank push!"
    )

    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

# Sidebar
with st.sidebar:
    st.title("🔥 Free Fire Guru")
    st.write("Your Gaming Assistant")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.write("Made for Free Fire players ❤️")

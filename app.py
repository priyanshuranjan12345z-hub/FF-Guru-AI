
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Free Fire Guru AI",
    page_icon="🔥",
    layout="centered"
)

# Connect OpenAI
try:
    client = OpenAI(
        api_key=st.secrets["OPENAI_API_KEY"]
    )
except Exception:
    st.error("API key missing. Please check Streamlit Secrets.")
    st.stop()

# AI instructions
INSTRUCTIONS = """
You are Free Fire Guru AI, a specialised gaming assistant.

Your job is to help Free Fire players with:
- Sensitivity settings
- Headshot techniques
- Character combinations
- Weapon knowledge
- Rank pushing strategies
- Clash Squad tips
- Gameplay improvement

Rules:
1. Give clear and useful answers.
2. Use simple English.
3. Support Hindi and Hinglish.
4. Give practical gaming advice.
5. Ask for the player's device model when
   recommending personalised sensitivity.
6. Never invent official game updates or codes.
7. If you do not know something, say so.
8. Focus on Free Fire and Free Fire MAX.
"""

st.title("🔥 FREE FIRE GURU AI")
st.subheader("Your Personal Gaming Assistant")

st.markdown(
    "Welcome, Gamer! 🎮 Ask me anything about Free Fire."
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat
with st.sidebar:
    st.title("🔥 Free Fire Guru")
    st.write("Your Gaming Assistant")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.caption("Powered by OpenAI")

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
question = st.chat_input("Ask your Free Fire question...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Free Fire Guru is thinking... 🔥"):
            try:
                response = client.responses.create(
                    model="gpt-6.2-astra",
                    instructions=INSTRUCTIONS,
                    input=st.session_state.messages,
                    max_output_tokens=700
                )

                answer = response.output_text

            except Exception as e:
                answer = (
                    "Sorry, I couldn't generate an answer. "
                    "Please check your API access, billing "
                    "and connection, then try again."
                )

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })



import streamlit as st

st.set_page_config(
    page_title="Free Fire Guru",
    page_icon="🔥",
    layout="centered"
)

st.title("🔥 Free Fire Guru")
st.caption("Your Ultimate Free Fire Gaming Assistant")

st.info("Welcome, Gamer! Ask me anything about Free Fire.")

# Free Fire knowledge base
knowledge = {
    "hello": "Hello, Gamer! 🔥 Welcome to Free Fire Guru. Ready for Booyah?",
    "hi": "Hey Gamer! What do you want to know about Free Fire?",
    "sensitivity": "Sensitivity depends on your device and playing style. Tell me your phone model for personalised starting settings.",
    "headshot": "For better headshots, keep your crosshair near the enemy's head, practise drag shots and adjust your sensitivity.",
    "drag": "Drag your fire button upwards smoothly while shooting. Practise with different weapons in Training Mode.",
    "rank": "For rank pushing, play strategically, avoid unnecessary fights and stay with your squad.",
    "clash squad": "In Clash Squad, communicate with your teammates, manage your money and use cover wisely.",
    "cs": "For CS Rank, choose weapons according to your role and coordinate with your squad.",
    "character": "Choose characters based on your playstyle. Tell me whether you are a rusher, sniper or support player.",
    "pet": "Choose a pet whose ability supports your playing style. What type of gameplay do you prefer?",
    "weapon": "Practise with different weapon types like ARs, SMGs and shotguns to find what suits you best.",
    "gun": "Your best gun depends on your range and playing style. Do you prefer close-range or long-range fights?",
    "sniper": "For sniping, practise aiming, positioning and timing. Avoid staying in one position for too long.",
    "shotgun": "For shotgun fights, practise movement, close-range aim and quick shots.",
    "mp40": "The MP40 is suited to close-range fights. Practise movement and aim control.",
    "m1887": "The M1887 is a close-range shotgun. Focus on accurate shots and good timing.",
    "awm": "The AWM is a powerful sniper rifle. Practise quick aiming and choosing safe positions.",
    "training": "Training Mode is great for practising aim, movement, recoil control and headshots.",
    "booyah": "BOOYAH! 🏆 Keep practising and play smart!",
    "guild": "A good guild needs active players, teamwork and regular communication.",
    "nickname": "Choose a short, unique nickname that matches your gaming personality.",
    "free fire max": "Free Fire MAX offers enhanced visuals. Choose the version that runs smoothly on your device.",
    "lag": "Try lowering graphics, closing background apps and maintaining a stable internet connection.",
    "ping": "Use a stable internet connection and avoid downloads while playing to help reduce ping.",
    "fps": "Lower graphics settings if your phone struggles to maintain smooth FPS.",
    "thank": "You're welcome, Gamer! Keep practising. 🔥",
    "bye": "Goodbye, Gamer! See you on the battlefield. 👋"
}

def get_response(message):
    message = message.lower().strip()

    for keyword, answer in knowledge.items():
        if keyword in message:
            return answer

    return (
        "I am still learning about that topic! 🤔 "
        "Try asking about sensitivity, headshots, weapons, "
        "characters, pets, rank push or Clash Squad."
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask your Free Fire question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    reply = get_response(user_input)

    with st.chat_message("assistant"):
        st.write(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()



import streamlit as st
import json
from streamlit_local_storage import LocalStorage

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Free Fire Guru",
    page_icon="🔥",
    layout="wide"
)

localS = LocalStorage()

st.markdown("""
<style>
.stApp {
    background-color: #101010;
}
h1, h2, h3 {
    color: #ffb000;
}
.stButton button {
    background-color: #ff8c00;
    color: white;
    border-radius: 10px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🔥 FREE FIRE GURU")
st.caption("YOUR ULTIMATE FREE FIRE GAMING ASSISTANT")

# ---------------- PHONE DATABASE ----------------

phones = {
    "Apple": ["iPhone 16", "iPhone 16 Plus", "iPhone 16 Pro",
              "iPhone 16 Pro Max", "iPhone 15", "iPhone 15 Pro",
              "iPhone 15 Pro Max", "Other"],
    "Samsung": ["Galaxy S24", "Galaxy S25", "Galaxy A55",
                "Galaxy A35", "Other"],
    "Redmi": ["Redmi Note 13", "Redmi Note 14", "Other"],
    "POCO": ["POCO X6", "POCO X7", "POCO F6", "Other"],
    "Realme": ["Realme 12 Pro", "Realme 13 Pro", "Other"],
    "OPPO": ["Reno 12", "Reno 13", "Other"],
    "Vivo": ["Vivo V30", "Vivo V40", "Other"],
    "iQOO": ["iQOO Neo 9", "iQOO Neo 10", "Other"],
    "OnePlus": ["OnePlus 12", "OnePlus 13", "Other"],
    "Infinix": ["GT 20 Pro", "GT 30 Pro", "Other"],
    "Tecno": ["Pova 6", "Pova 7", "Other"],
    "Motorola": ["Edge 50", "Edge 60", "Other"],
    "Google Pixel": ["Pixel 8", "Pixel 9", "Other"],
    "Nothing": ["Phone 2", "Phone 3", "Other"],
    "ASUS ROG": ["ROG Phone 8", "ROG Phone 9", "Other"],
    "Other Android": ["Other"]
}

brands = list(phones.keys())

# ---------------- SENSITIVITY PRESETS ----------------

scopes = [
    "General",
    "Red Dot",
    "2x Scope",
    "4x Scope",
    "Sniper Scope",
    "Free Look"
]

presets = {
    "Headshot": [185, 180, 175, 165, 85, 150],
    "Rusher": [190, 185, 180, 170, 90, 150],
    "Balanced": [175, 170, 165, 155, 80, 140]
}

# ---------------- LOAD PENDING PROFILE ----------------

if "pending_profile" in st.session_state:
    pending = st.session_state.pop("pending_profile")

    st.session_state["brand_widget"] = pending["brand"]
    st.session_state["model_widget"] = pending["model"]
    st.session_state["style_widget"] = pending["style"]

    for i, scope in enumerate(scopes):
        st.session_state[f"sens_{i}"] = int(
            pending["settings"][scope]
        )

    st.session_state["active_preset"] = (
        pending["brand"] + "|" +
        pending["model"] + "|" +
        pending["style"]
    )

# ---------------- SIDEBAR ----------------

st.sidebar.title("📱 Sensitivity Finder")

brand = st.sidebar.selectbox(
    "Select phone brand",
    brands,
    key="brand_widget"
)

model_options = phones[brand]

model_choice = st.sidebar.selectbox(
    "Choose phone model",
    model_options,
    key="model_widget"
)

if model_choice == "Other":
    model = st.sidebar.text_input(
        "Enter your phone model",
        key="custom_model"
    )
else:
    model = model_choice

style = st.sidebar.selectbox(
    "Playing style",
    ["Headshot", "Rusher", "Balanced"],
    key="style_widget"
)

st.sidebar.caption(
    "Settings are starting recommendations. "
    "Test and adjust them to your comfort."
)

# ---------------- SENSITIVITY FINDER ----------------

st.header("🎯 CUSTOM SENSITIVITY SETTINGS")

if not model.strip():
    st.warning("Please enter your phone model.")
else:
    st.write(f"**Device:** {brand} {model}")
    st.write(f"**Playing style:** {style}")

    current_preset = f"{brand}|{model}|{style}"

    if st.session_state.get("active_preset") != current_preset:
        for i, scope in enumerate(scopes):
            st.session_state[f"sens_{i}"] = presets[style][i]

        st.session_state["active_preset"] = current_preset

    values = {}

    for i, scope in enumerate(scopes):
        values[scope] = st.slider(
            scope,
            min_value=0,
            max_value=200,
            key=f"sens_{i}"
        )

    if st.button("🔄 Reset Recommendations"):
        for i, scope in enumerate(scopes):
            st.session_state[f"sens_{i}"] = presets[style][i]
        st.rerun()

    st.subheader("📋 Your Sensitivity Settings")

    settings_text = (
        f"🔥 FREE FIRE GURU\n"
        f"Device: {brand} {model}\n"
        f"Style: {style}\n\n"
    )

    for scope, value in values.items():
        settings_text += f"{scope}: {value}/200\n"

    st.code(settings_text, language="text")

    # ---------------- PROFILE MANAGER ----------------

    st.divider()
    st.header("💾 SAVE YOUR PROFILES")

    profile_name = st.text_input(
        "Profile name",
        placeholder="Example: My iPhone Headshot"
    )

    col1, col2, col3 = st.columns(3)

    profile_key = "ffg_profile_" + profile_name.strip()

    if col1.button("💾 Save Profile"):
        if not profile_name.strip():
            st.warning("Enter a profile name first.")
        elif len(profile_name) > 50:
            st.warning("Profile name must be 50 characters or less.")
        else:
            profile_data = {
                "brand": brand,
                "model": model,
                "style": style,
                "settings": values
            }

            localS.setItem(
                profile_key,
                json.dumps(profile_data)
            )

            st.success("Profile saved! 🔥")

    if col2.button("📂 Load Profile"):
        if not profile_name.strip():
            st.warning("Enter the profile name first.")
        else:
            saved = localS.getItem(profile_key)

            if saved:
                try:
                    profile = json.loads(saved)

                    if (
                        profile["brand"] not in brands
                        or profile["style"] not in presets
                        or not all(
                            scope in profile["settings"]
                            and 0 <= int(profile["settings"][scope]) <= 200
                            for scope in scopes
                        )
                    ):
                        raise ValueError("Invalid profile")

                    st.session_state["pending_profile"] = profile
                    st.rerun()

                except (ValueError, TypeError, KeyError, json.JSONDecodeError):
                    st.error("This profile is invalid.")
            else:
                st.warning("Profile not found. Check the name.")

    if col3.button("🗑️ Delete Profile"):
        if not profile_name.strip():
            st.warning("Enter the profile name first.")
        else:
            localS.deleteItem(profile_key)
            st.success("Delete request sent. Refresh if needed.")

# ---------------- CHATBOT ----------------

st.divider()
st.header("💬 CHAT WITH GURU")

knowledge = {
    "hello": "Hello Gamer! 🔥 Welcome to Free Fire Guru!",
    "hi": "Hey Gamer! Ready for Booyah?",
    "headshot": "Keep your crosshair near the enemy's head and practise smooth drag shots.",
    "drag": "Drag your fire button upwards smoothly while shooting.",
    "rank": "Play strategically, avoid unnecessary fights and stay with your squad.",
    "clash squad": "Communicate with teammates, manage your money and use cover wisely.",
    "character": "Choose characters according to your playing style.",
    "pet": "Choose a pet whose ability supports your gameplay.",
    "weapon": "Practise with ARs, SMGs and shotguns to find your best weapon.",
    "gun": "Your best gun depends on your range and playing style.",
    "sniper": "Practise aiming, positioning and timing.",
    "shotgun": "Practise close-range aim, movement and quick shots.",
    "mp40": "The MP40 is suited to close-range fights.",
    "m1887": "The M1887 is a close-range shotgun.",
    "awm": "The AWM is a powerful sniper rifle.",
    "training": "Training Mode is great for practising aim and movement.",
    "booyah": "BOOYAH! 🏆 Keep practising!",
    "guild": "A good guild needs active players and teamwork.",
    "lag": "Try lowering graphics and closing background apps.",
    "ping": "Use a stable internet connection to help reduce ping.",
    "fps": "Lower graphics settings if your phone struggles to maintain smooth FPS.",
    "thank": "You're welcome, Gamer! 🔥",
    "bye": "Goodbye, Gamer! See you on the battlefield!"
}

def get_response(message):
    message = message.lower().strip()

    if "sensitivity" in message:
        return "Use the Sensitivity Finder in the sidebar to customise your settings!"

    for keyword, answer in knowledge.items():
        if keyword in message:
            return answer

    return (
        "I'm still learning! Try asking about headshots, "
        "weapons, characters, rank push or Clash Squad."
    )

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

if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.divider()
st.caption("🔥 Free Fire Guru | Made for Gamers")




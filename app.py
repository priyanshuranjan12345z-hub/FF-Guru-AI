
import streamlit as st

st.set_page_config(
    page_title="Free Fire Guru",
    page_icon="🔥",
    layout="wide"
)

st.title("🔥 Free Fire Guru")
st.caption("Your Ultimate Free Fire Gaming Assistant")

# Phone brands
brands = [
    "Apple", "Samsung", "Redmi", "POCO", "Realme",
    "OPPO", "Vivo", "iQOO", "OnePlus", "Infinix",
    "Tecno", "Motorola", "Google Pixel", "Nothing",
    "ASUS ROG", "Other Android"
]

# Starting sensitivity presets (0–200)
presets = {
    "Headshot": [185, 180, 175, 165, 85, 150],
    "Rusher": [190, 185, 180, 170, 90, 150],
    "Balanced": [175, 170, 165, 155, 80, 140]
}

scopes = [
    "General",
    "Red Dot",
    "2x Scope",
    "4x Scope",
    "Sniper Scope",
    "Free Look"
]

st.sidebar.header("📱 Sensitivity Finder")

brand = st.sidebar.selectbox(
    "Select phone brand",
    brands
)

model = st.sidebar.text_input(
    "Enter phone model",
    value="iPhone 16" if brand == "Apple" else ""
)

style = st.sidebar.selectbox(
    "Select playing style",
    ["Headshot", "Rusher", "Balanced"]
)

st.sidebar.caption(
    "Presets are general starting recommendations, "
    "not officially verified settings for every device."
)

# Sensitivity controls
st.header("🎯 Custom Sensitivity Settings")

if not model.strip():
    st.info("Enter your phone model to customise your settings.")
else:
    preset = presets[style]

    st.write(f"**Device:** {brand} {model}")
    st.write(f"**Playing style:** {style}")

    # Reset sliders when the selected preset changes
    preset_key = f"{brand}_{model}_{style}"

    if st.session_state.get("preset_key") != preset_key:
        for i, scope in enumerate(scopes):
            st.session_state[f"sens_{i}"] = preset[i]

        st.session_state["preset_key"] = preset_key

    values = {}

    for i, scope in enumerate(scopes):
        values[scope] = st.slider(
            scope,
            min_value=0,
            max_value=200,
            key=f"sens_{i}"
        )

    if st.button("Reset to recommended settings"):
        for i, scope in enumerate(scopes):
            st.session_state[f"sens_{i}"] = preset[i]

        st.rerun()

    if st.button("Show my sensitivity settings"):
        st.success("Your custom sensitivity settings are ready!")

        for scope, value in values.items():
            st.write(f"**{scope}:** {value}/200")

        st.caption(
            "Test these values in Training Mode and adjust "
            "according to your comfort."
        )

st.divider()

# Free Fire knowledge base
knowledge = {
    "hello": "Hello Gamer! 🔥 Welcome to Free Fire Guru!",
    "hi": "Hey Gamer! Ready for Booyah?",
    "headshot": "Keep your crosshair near the enemy's head and practise smooth drag shots.",
    "drag": "Drag your fire button upwards smoothly while shooting. Practise in Training Mode.",
    "rank": "Play strategically, avoid unnecessary fights and stay with your squad.",
    "clash squad": "Communicate with teammates, manage your money and use cover wisely.",
    "character": "Choose characters according to your playing style.",
    "pet": "Choose a pet whose ability supports your gameplay.",
    "weapon": "Practise with ARs, SMGs and shotguns to find your best weapon.",
    "gun": "Your best gun depends on your range and playing style.",
    "sniper": "Practise aiming, positioning and timing for better sniping.",
    "shotgun": "Practise close-range aim, movement and quick shots.",
    "mp40": "The MP40 is suited to close-range fights. Practise movement and aim control.",
    "m1887": "The M1887 is a close-range shotgun. Focus on accurate shots.",
    "awm": "The AWM is a powerful sniper rifle. Practise quick aiming.",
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
        return (
            "Open the Sensitivity Finder in the sidebar. "
            "Choose your phone, playing style and adjust the sliders!"
        )

    for keyword, answer in knowledge.items():
        if keyword in message:
            return answer

    return (
        "I'm still learning! Try asking about headshots, "
        "weapons, characters, rank push or Clash Squad."
    )

# Chat section

# Saved Sensitivity Profiles
st.divider()
st.header("💾 My Sensitivity Profiles")

profile_name = st.text_input(
    "Enter profile name",
    placeholder="Example: My iPhone 16 Headshot"
)

col1, col2, col3 = st.columns(3)

if col1.button("💾 Save Profile"):
    if profile_name.strip():
        profile_data = {
            "brand": brand,
            "model": model,
            "style": style,
            "settings": values
        }

        localS.setItem(
            "ffg_profile_" + profile_name.strip(),
            json.dumps(profile_data)
        )

        st.success("Profile saved! 🔥")
    else:
        st.warning("Please enter a profile name.")

if col2.button("📂 Load Profile"):
    if profile_name.strip():
        saved_data = localS.getItem(
            "ffg_profile_" + profile_name.strip()
        )

        if saved_data:
            try:
                profile = json.loads(saved_data)

                for i, scope in enumerate(scopes):
                    st.session_state[f"sens_{i}"] = int(
                        profile["settings"][scope]
                    )

                st.session_state["preset_key"] = (
                    f"{profile['brand']}_"
                    f"{profile['model']}_"
                    f"{profile['style']}"
                )

                st.success("Profile loaded! 🔥")
                st.rerun()

            except Exception:
                st.error("Could not read this profile.")
        else:
            st.warning("Profile not found. Try refreshing the page.")
    else:
        st.warning("Enter the profile name first.")

if col3.button("🗑️ Delete Profile"):
    if profile_name.strip():
        localS.deleteItem(
            "ffg_profile_" + profile_name.strip()
        )
        st.success("Delete request sent. Refresh if needed.")
    else:
        st.warning("Enter the profile name first.")

st.header("💬 Chat with Guru")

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


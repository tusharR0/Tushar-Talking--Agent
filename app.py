import os

import requests
import streamlit as st

st.set_page_config(page_title="Tushar Talking Agent", page_icon="💬", layout="centered")
st.title("💬 Tushar Talking Agent")
st.caption("A conversational assistant for checking availability and scheduling meetings.")

# Configure BACKEND_URL in Streamlit app Secrets after deploying the API.
BACKEND_URL = st.secrets.get(
    "BACKEND_URL",
    os.getenv("BACKEND_URL", "http://127.0.0.1:8000"),
).rstrip("/")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.expander("💡 Example prompts", expanded=True):
    st.markdown(
        """
        - Book a meeting tomorrow at 3 PM
        - Do I have time this Friday?
        - Schedule something tomorrow afternoon
        - Book a meeting between 3 PM and 5 PM tomorrow
        """
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask me to book a meeting...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Checking your calendar..."):
            try:
                response = requests.post(
                    f"{BACKEND_URL}/",
                    json={"message": user_input},
                    timeout=30,
                )
                response.raise_for_status()
                bot_reply = response.json().get("response", "The backend returned an empty response.")
            except requests.RequestException as exc:
                bot_reply = (
                    "I couldn't reach the scheduling service. Please check the backend deployment "
                    "and BACKEND_URL setting, then try again."
                )
            except ValueError:
                bot_reply = "The scheduling service returned an invalid response."

        st.markdown(bot_reply)

    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

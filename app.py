import os
import requests
import streamlit as st

st.set_page_config(page_title="Tushar Talking Agent", page_icon="💬", layout="centered")
st.title("💬 Tushar's Appointment Assistant")
st.caption("Schedule meetings using natural language and Google Calendar.")

# Set BACKEND_URL in Streamlit Community Cloud → App settings → Secrets.
BACKEND_URL = st.secrets.get(
    "BACKEND_URL", os.getenv("BACKEND_URL", "http://127.0.0.1:8000")
).rstrip("/")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.expander("💡 Example prompts", expanded=True):
    st.markdown(
        "- **Book a meeting tomorrow at 3 PM**\n"
        "- **Do I have time this Friday?**\n"
        "- **Schedule something tomorrow afternoon**\n"
        "- **Book a meeting between 3–5 PM tomorrow**"
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me to book a meeting..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Checking your calendar..."):
            try:
                response = requests.post(
                    f"{BACKEND_URL}/",
                    json={"message": prompt},
                    timeout=45,
                )
                response.raise_for_status()
                reply = response.json().get("response", "The backend returned an empty response.")
            except requests.RequestException:
                reply = "I couldn't reach the scheduling service. Please check the backend deployment and try again."
            st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})

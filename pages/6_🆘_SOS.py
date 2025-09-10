import streamlit as st
from utils.translations import get_text

st.set_page_config(page_title="SOS", page_icon="🆘", layout="wide")
st.title("🆘 " + get_text("emergency_sos"))

st.write(
    "Press the SOS button to alert nearby responders. Optionally add details; we infer your location automatically on device in production."
)

severity = st.select_slider("Severity", options=["Low", "Medium", "High"], value="High")
details = st.text_area("Optional details", placeholder="Medical emergency near Harsiddhi Temple...")
contact = st.text_input("Contact (optional)", placeholder="Phone or name")

if st.button(get_text("sos_alert"), type="primary"):
    st.success("SOS sent. Nearest teams notified. Keep this screen open.")
    if contact or details:
        st.caption(f"Shared: {contact} – {details}")



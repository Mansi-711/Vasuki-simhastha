import json
from pathlib import Path

import streamlit as st

import os
if os.environ.get("SHOW_ADMIN", "0") != "1":
    raise SystemExit  # Hide from sidebar and direct nav unless env set

st.set_page_config(page_title="Admin Simulator", page_icon="🛠️", layout="wide")
st.title("🛠️ Admin Simulator – Update Mock Data")

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True, parents=True)
FACILITIES_FILE = DATA_DIR / "facilities.json"
HEAT_FILE = DATA_DIR / "crowd_points.json"

default_facilities = {
    "parking": [
        {"name": "Parking A", "lat": 23.182, "lon": 75.78, "available": 120, "capacity": 200},
        {"name": "Parking B", "lat": 23.171, "lon": 75.792, "available": 45, "capacity": 120},
    ],
    "temple": [
        {"name": "Mahakaleshwar Temple", "lat": 23.1765, "lon": 75.7864}
    ],
    "medical": [
        {"name": "Medical Camp 1", "lat": 23.177, "lon": 75.784}
    ],
    "sanitation": [
        {"name": "Sanitation Point 1", "lat": 23.1752, "lon": 75.7892}
    ],
    "water": [{"name": "Water Point 1", "lat": 23.174, "lon": 75.783}],
    "food": [{"name": "Langar 1", "lat": 23.176, "lon": 75.79}],
    "police": [{"name": "Police Booth 1", "lat": 23.175, "lon": 75.795}],
    "help": [{"name": "Help Desk 1", "lat": 23.172, "lon": 75.794}],
}

facilities_text = st.text_area(
    "Facilities JSON", value=json.dumps(default_facilities, indent=2), height=260
)

if st.button("Save facilities"):
    try:
        data = json.loads(facilities_text)
        FACILITIES_FILE.write_text(json.dumps(data, indent=2))
        st.success("Saved to data/facilities.json")
    except Exception as e:
        st.error(f"Invalid JSON: {e}")

st.divider()
st.caption("Heatmap points are refreshed from the Crowd page. Use this page for facilities and parking with capacity/availability.")



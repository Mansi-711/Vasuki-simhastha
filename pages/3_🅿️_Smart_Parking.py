import json
from math import radians, sin, cos, asin, sqrt
from pathlib import Path

import streamlit as st
from utils.translations import get_text

st.set_page_config(page_title="Smart Parking", page_icon="🅿️", layout="wide")
st.title("🅿️ " + get_text("smart_parking"))

DATA_DIR = Path("data")
PARK_FILE = DATA_DIR / "facilities.json"


def haversine(lat1, lon1, lat2, lon2):
    r = 6371
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    c = 2 * asin(sqrt(a))
    return r * c


def load_parking():
    if PARK_FILE.exists():
        return json.loads(PARK_FILE.read_text()).get("parking", [])
    return []


st.sidebar.subheader("Your Location (optional)")
user_place = st.sidebar.text_input("Landmark/Address", "Mahakaleshwar Temple")
lat = 23.1765
lon = 75.7885

lots = load_parking()
if not lots:
    # Seed example data if missing
    seed = [
        {"name": "Govt Parking A", "lat": 23.182, "lon": 75.78, "capacity": 220, "available": 150},
        {"name": "Govt Parking B", "lat": 23.171, "lon": 75.792, "capacity": 120, "available": 30},
        {"name": "Govt Parking C", "lat": 23.168, "lon": 75.799, "capacity": 300, "available": 210},
        {"name": "Govt Parking D", "lat": 23.185, "lon": 75.775, "capacity": 180, "available": 95},
    ]
    data_path = Path("data") / "facilities.json"
    data = {"parking": seed}
    data_path.write_text(json.dumps(data, indent=2))
    lots = seed

for lot in lots:
    lot.setdefault("capacity", 200)
    lot.setdefault("available", 100)
    lot["occupied"] = max(0, lot["capacity"] - lot.get("available", 0))
    lot["distance_km"] = round(haversine(lat, lon, lot["lat"], lot["lon"]), 2)

lots = sorted(lots, key=lambda x: (x["distance_km"], -x.get("available", 0)))

st.subheader(get_text("parking_lots"))
for lot in lots[:5]:
    cols = st.columns([2,1,1,1])
    with cols[0]:
        st.write(f"**{lot['name']}** ({lot['distance_km']} km)")
    with cols[1]:
        st.metric("Capacity", lot["capacity"])
    with cols[2]:
        st.metric("Occupied", lot["occupied"])
    with cols[3]:
        st.metric("Free", lot.get("available", 0))
    st.progress(min(1.0, lot["occupied"] / max(1, lot["capacity"])) )
    maps_link = f"https://www.google.com/maps/dir/?api=1&origin={user_place.replace(' ','+')}&destination={lot['lat']},{lot['lon']}"
    st.link_button("Open in Google Maps", maps_link)

if lots:
    best = lots[0]
    st.success(
        f"Suggested parking: {best['name']} ({best['distance_km']} km, {best.get('available', 0)} free)"
    )
    st.caption("Occupancy values can be fed from CV analytics counting empty slots.")
else:
    st.warning("No parking data available.")
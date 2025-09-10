import json
import random
from pathlib import Path

import folium
from folium.plugins import MarkerCluster, HeatMap
from streamlit_folium import st_folium
import streamlit as st
from utils.translations import get_text

st.set_page_config(page_title="Maps", page_icon="🗺️", layout="wide")
st.title("🗺️ " + get_text("live_map"))

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True, parents=True)
FACILITIES_FILE = DATA_DIR / "facilities.json"

DEFAULT_CENTER = [23.1765, 75.7885]  # Ujjain approx

DEFAULT_DATA = {
    "parking": [
        {"name": "Parking A", "lat": 23.182, "lon": 75.78, "available": 120, "capacity": 200},
        {"name": "Parking B", "lat": 23.171, "lon": 75.792, "available": 45, "capacity": 120},
    ],
    "temple": [
        {"name": "Mahakaleshwar Temple", "lat": 23.1765, "lon": 75.7864},
        {"name": "Harsiddhi Temple", "lat": 23.1783, "lon": 75.7818},
        {"name": "Kal Bhairav Temple", "lat": 23.1750, "lon": 75.7890},
    ],
    "medical": [
        {"name": "Medical Camp 1", "lat": 23.177, "lon": 75.784},
        {"name": "Medical Camp 2", "lat": 23.169, "lon": 75.799},
    ],
    "water": [
        {"name": "Water Point 1", "lat": 23.174, "lon": 75.783},
        {"name": "Water Point 2", "lat": 23.179, "lon": 75.791},
    ],
    "food": [
        {"name": "Langar 1", "lat": 23.176, "lon": 75.79},
        {"name": "Food Court", "lat": 23.173, "lon": 75.786},
        {"name": "Prasad Center", "lat": 23.1755, "lon": 75.7875},
    ],
    "sanitation": [
        {"name": "Sanitation Point 1", "lat": 23.1752, "lon": 75.7892},
        {"name": "Sanitation Point 2", "lat": 23.1704, "lon": 75.7935},
    ],
    "police": [
        {"name": "Police Booth 1", "lat": 23.175, "lon": 75.795},
        {"name": "Police Booth 2", "lat": 23.181, "lon": 75.787},
    ],
    "help": [
        {"name": "Help Desk 1", "lat": 23.172, "lon": 75.794},
    ],
}


def load_facilities() -> dict:
    if FACILITIES_FILE.exists():
        return json.loads(FACILITIES_FILE.read_text(encoding="utf-8"))
    return DEFAULT_DATA


def save_facilities(data: dict) -> None:
    FACILITIES_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


data = load_facilities()

# Crowd density check section
st.subheader("🔥 " + get_text("crowd_monitoring"))
col1, col2 = st.columns([2, 1])

with col1:
    place_query = st.text_input(get_text("check_crowd"), placeholder="e.g., Mahakaleshwar Temple")

with col2:
    crowd_toggle = st.checkbox(get_text("show_heatmap"))

# Population estimates for known places
if place_query:
    place_pop = {
        "mahakaleshwar": 25000,
        "harsiddhi": 12000,
        "ram ghat": 18000,
        "kal bhairav": 8000,
        "parking": 5000,
        "medical": 2000,
    }
    key = place_query.strip().lower()
    for k, v in list(place_pop.items()):
        if k in key:
            st.metric(get_text("estimated_population"), f"{v:,}")
            break

st.divider()

# Map and filters
left, right = st.columns([3, 1])

with right:
    st.subheader(get_text("filters"))
    show_layers = {
        "parking": st.checkbox(get_text("parking"), True),
        "temple": st.checkbox(get_text("temple"), True),
        "medical": st.checkbox(get_text("medical"), True),
        "water": st.checkbox(get_text("water"), True),
        "food": st.checkbox(get_text("food"), True),
        "sanitation": st.checkbox(get_text("sanitation"), True),
        "police": st.checkbox(get_text("police"), True),
        "help": st.checkbox(get_text("help"), True),
    }

with left:
    # High‑detail tiles for Ujjain with better realism
    fmap = folium.Map(location=DEFAULT_CENTER, zoom_start=14, tiles="OpenStreetMap")

    clusters = {k: MarkerCluster(name=k.capitalize()) for k, v in data.items()}
    for name, cluster in clusters.items():
        cluster.add_to(fmap)

    if show_layers.get("parking"):
        for p in data.get("parking", []):
            folium.Marker(
                [p["lat"], p["lon"]],
                popup=f"{p['name']} – {p.get('available', 0)} free",
                tooltip=p["name"],
                icon=folium.Icon(color="green", icon="car", prefix="fa"),
            ).add_to(clusters["parking"])

    def add_simple(layer_key: str, color: str, icon: str):
        if show_layers.get(layer_key):
            for item in data.get(layer_key, []):
                folium.Marker(
                    [item["lat"], item["lon"]],
                    popup=item["name"],
                    tooltip=item["name"],
                    icon=folium.Icon(color=color, icon=icon, prefix="fa"),
                ).add_to(clusters[layer_key])

    add_simple("temple", "purple", "star")
    add_simple("medical", "red", "plus")
    add_simple("water", "blue", "tint")
    add_simple("food", "orange", "cutlery")
    add_simple("sanitation", "lightgray", "trash")
    add_simple("police", "darkpurple", "shield")
    add_simple("help", "cadetblue", "info")

    # Optional crowd heatmap overlay using simulated points if file exists
    crowd_path = DATA_DIR / "crowd_points.json"
    if crowd_toggle and crowd_path.exists():
        try:
            pts = json.loads(crowd_path.read_text())
            HeatMap(pts, radius=18, blur=28, max_zoom=17, name="Crowd").add_to(fmap)
        except Exception:
            pass

    folium.LayerControl().add_to(fmap)
    map_state = st_folium(fmap, width="100%", height=640)

    if map_state and map_state.get("last_object_clicked_popup"):
        st.caption(f"Selected: {map_state['last_object_clicked_popup']}")

st.divider()

# Integrated routing section
st.subheader("🧭 " + get_text("route"))
col_a, col_b, col_c = st.columns([3,3,1])
with col_a:
    source = st.text_input(get_text("from"), placeholder="e.g., Mahakaleshwar Temple")
with col_b:
    destination = st.text_input(get_text("to"), placeholder="e.g., Parking A / Harsiddhi Temple")
with col_c:
    go = st.button(get_text("route"))

if go and destination:
    # For prototype, open Google Maps name-based directions
    import urllib.parse as up
    url = (
        "https://www.google.com/maps/dir/?api=1&" +
        (f"origin={up.quote(source)}&" if source else "") +
        f"destination={up.quote(destination)}&travelmode=walking"
    )
    st.link_button("Open walking route in Google Maps", url)
    st.caption("Festival-aware routing with barricade avoidance will be integrated into backend router.")
import io
import json
from pathlib import Path
import numpy as np
from PIL import Image
import streamlit as st
from utils.translations import get_text

st.set_page_config(page_title="Lost & Found", page_icon="🧾", layout="wide")
st.title("🧾 " + get_text("lost_found"))

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True, parents=True)
REPORTS_FILE = DATA_DIR / "lost_found_reports.json"


def average_hash(img: Image.Image, hash_size: int = 8) -> np.ndarray:
    img = img.convert("L").resize((hash_size, hash_size), Image.BILINEAR)
    pixels = np.asarray(img, dtype=np.float32)
    return pixels > pixels.mean()


def hamming_distance(a: np.ndarray, b: np.ndarray) -> int:
    return int(np.bitwise_xor(a, b).sum())


uploaded = st.file_uploader("Upload photo", type=["png", "jpg", "jpeg"])

tab1, tab2 = st.tabs([get_text("report_lost"), get_text("image_search")])

with tab1:
    st.subheader("Create a report")
    status = st.selectbox("Status", ["Lost", "Found"])
    summary = st.text_area("Short description", placeholder="Red backpack near river ghats...")
    contact = st.text_input("Contact details", placeholder="Phone or email")
    img_file = st.file_uploader("Attach image", type=["png", "jpg", "jpeg"], key="lf_image")
    if st.button("Submit report"):
        ah = None
        if img_file:
            ah = average_hash(Image.open(img_file)).astype(int).tolist()
        report = {"status": status, "summary": summary, "contact": contact, "hash": ah}
        existing = []
        if REPORTS_FILE.exists():
            existing = json.loads(REPORTS_FILE.read_text())
        existing.append(report)
        REPORTS_FILE.write_text(json.dumps(existing, indent=2))
        st.success("Report submitted. You will be contacted if there is a match.")
        # Show back the submitted item
        st.subheader("Your submission")
        if img_file:
            st.image(Image.open(img_file), width=220)
        st.write(f"Name: {contact}")
        st.write(f"Summary: {summary}")

with tab2:
    st.subheader("Search by image")
    qimg = st.file_uploader("Upload image to search", type=["png", "jpg", "jpeg"], key="search_img")
    if qimg:
        qh = average_hash(Image.open(qimg))
        db = json.loads(REPORTS_FILE.read_text()) if REPORTS_FILE.exists() else []
        scored = []
        for idx, r in enumerate(db):
            if r.get("hash") is None:
                continue
            dist = hamming_distance(qh, np.array(r["hash"], dtype=bool))
            scored.append((idx, r, dist))
        scored.sort(key=lambda x: x[2])
        if not scored:
            st.warning("No image-based reports to compare.")
        else:
            for idx, r, dist in scored[:5]:
                st.write(f"Match score: {64 - dist}/64 – {r['status']} · {r['summary']} · Contact: {r['contact']}")

st.caption("Demo uses simple perceptual hash. Replace with CLIP/FaceNet embeddings in production.")
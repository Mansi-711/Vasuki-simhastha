import streamlit as st
from utils.ui import render_topbar
from utils.translations import get_text

st.set_page_config(page_title="Smart Simhastha – Smart Pilgrim", page_icon="🕉️", layout="wide")

# Professional festival-themed styling with smooth transitions
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff7e6 0%, #ffe0b2 50%, #ffcc80 100%);
    background-attachment: fixed;
}

.hero-section {
    background: linear-gradient(rgba(0,0,0,0.4), rgba(0,0,0,0.4)), 
                url('https://images.unsplash.com/photo-1578662996442-48f60103fc96?q=80&w=800&auto=format&fit=crop');
    background-size: cover;
    background-position: center;
    padding: 4rem 2rem;
    border-radius: 20px;
    margin: 2rem 0;
    text-align: center;
    color: white;
    box-shadow: 0 20px 40px rgba(0,0,0,0.3);
}

.hero-title {
    font-size: 3.5rem;
    font-weight: bold;
    margin-bottom: 1rem;
    text-shadow: 3px 3px 6px rgba(0,0,0,0.5);
    animation: fadeInUp 1s ease-out;
}

.hero-subtitle {
    font-size: 1.3rem;
    margin-bottom: 2rem;
    opacity: 0.95;
    animation: fadeInUp 1s ease-out 0.3s both;
}

.feature-card {
    background: rgba(255,255,255,0.95);
    border-radius: 15px;
    padding: 2rem;
    margin: 1rem 0;
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    transition: all 0.3s ease;
    border-left: 5px solid #ff6f00;
    position: relative;
    overflow: hidden;
}

.feature-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 25px 50px rgba(0,0,0,0.2);
    border-left-color: #ff8f00;
}

.feature-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
    transition: left 0.5s;
}

.feature-card:hover::before {
    left: 100%;
}

.feature-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
    display: block;
}

.feature-title {
    font-size: 1.5rem;
    font-weight: bold;
    color: #ff6f00;
    margin-bottom: 0.5rem;
}

.feature-desc {
    color: #666;
    line-height: 1.6;
}

.place-card {
    background: linear-gradient(135deg, #ff6f00, #ff8f00);
    color: white;
    border-radius: 15px;
    padding: 2rem;
    margin: 1rem 0;
    text-align: center;
    box-shadow: 0 10px 30px rgba(255, 111, 0, 0.3);
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.place-card:hover {
    transform: scale(1.05);
    box-shadow: 0 20px 40px rgba(255, 111, 0, 0.4);
}

.place-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
    transition: left 0.5s;
}

.place-card:hover::before {
    left: 100%;
}

.place-icon {
    font-size: 2.5rem;
    margin-bottom: 1rem;
    display: block;
}

.place-title {
    font-size: 1.3rem;
    font-weight: bold;
    margin-bottom: 0.5rem;
}

.place-desc {
    opacity: 0.9;
    line-height: 1.5;
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.fade-in {
    animation: fadeInUp 0.8s ease-out;
}

.stButton > button {
    background: linear-gradient(135deg, #ff6f00, #ff8f00);
    color: white;
    border: none;
    border-radius: 25px;
    padding: 0.5rem 2rem;
    font-weight: bold;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 20px rgba(255, 111, 0, 0.4);
}
</style>
""", unsafe_allow_html=True)

render_topbar()

# Hero Section
st.markdown(f"""
<div class="hero-section fade-in">
    <div class="hero-title">{get_text("welcome")}</div>
    <div class="hero-subtitle">{get_text("subtitle")}</div>
</div>
""", unsafe_allow_html=True)

# Features Section
st.markdown(f"## {get_text('explore_features')}")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="feature-card fade-in">
        <div class="feature-icon">🗺️</div>
        <div class="feature-title">{get_text('live_map')}</div>
        <div class="feature-desc">Real-time facilities map with temples, food stalls, medical camps, and crowd monitoring</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🗺️ Navigate to Live Map", key="map_btn"):
        st.switch_page("pages/1_📍_Facilities_Map.py")

with col2:
    st.markdown(f"""
    <div class="feature-card fade-in">
        <div class="feature-icon">🅿️</div>
        <div class="feature-title">{get_text('smart_parking')}</div>
        <div class="feature-desc">Find nearest government parking with live availability and computer vision updates</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🅿️ Navigate to Smart Parking", key="parking_btn"):
        st.switch_page("pages/3_🅿️_Smart_Parking.py")

with col3:
    st.markdown(f"""
    <div class="feature-card fade-in">
        <div class="feature-icon">🧾</div>
        <div class="feature-title">{get_text('lost_found')}</div>
        <div class="feature-desc">Report lost items or people with AI-powered image matching and search</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🧾 Navigate to Lost & Found", key="lost_btn"):
        st.switch_page("pages/5_🧾_Lost_and_Found.py")

# About Festival Section
st.markdown(f"## {get_text('about_festival')}")
st.markdown(f"""
<div class="feature-card fade-in">
    <p style="font-size: 1.1rem; line-height: 1.6;">{get_text('festival_desc')}</p>
</div>
""", unsafe_allow_html=True)

# Key Places Section
st.markdown(f"## {get_text('key_places')}")

col1, col2 = st.columns(2)

# Temple data with images and details
temple_data = {
    "mahakaleshwar": {
        "name": get_text("mahakaleshwar"),
        "description": "One of the 12 Jyotirlingas, the most sacred Shiva temple",
        "history": "Mahakaleshwar Temple is one of the 12 Jyotirlingas dedicated to Lord Shiva. The temple is believed to have been built in the 6th century CE and has been renovated several times. The lingam is believed to be swayambhu (self-manifested) and is one of the most powerful Shiva temples in India.",
        "importance": "This temple is considered extremely sacred as it houses one of the 12 Jyotirlingas. Devotees believe that a visit to this temple can grant moksha (liberation). The temple is especially significant during Simhastha Kumbh Mela.",
        "architecture": "The temple features a three-story structure with intricate carvings and a golden spire. The sanctum sanctorum houses the swayambhu lingam, and the temple complex includes several smaller shrines.",
        "timings": "4:00 AM - 11:00 PM (Daily)"
    },
    "harsiddhi": {
        "name": get_text("harsiddhi"),
        "description": "Ancient temple dedicated to Goddess Harsiddhi",
        "history": "Harsiddhi Temple is dedicated to Goddess Harsiddhi, a form of Durga. The temple is believed to be over 1000 years old and is mentioned in ancient texts. It is one of the Shakti Peethas and holds great significance for devotees of the Divine Mother.",
        "importance": "This temple is considered one of the 51 Shakti Peethas where parts of Goddess Sati's body fell. It is believed that worshipping here can fulfill all desires and provide protection from negative energies.",
        "architecture": "The temple features traditional Hindu architecture with a tall spire and intricate stone carvings. The main deity is housed in the sanctum, and the temple complex includes several smaller shrines.",
        "timings": "5:00 AM - 10:00 PM (Daily)"
    },
    "ram_ghat": {
        "name": get_text("ram_ghat"),
        "description": "Sacred bathing ghat on the Shipra River",
        "history": "Ram Ghat is one of the most sacred bathing ghats on the Shipra River. It is believed that Lord Rama visited this ghat during his exile. The ghat has been a center of religious activities for centuries and is especially important during Kumbh Mela.",
        "importance": "Taking a holy dip in the Shipra River at Ram Ghat is considered highly auspicious and is believed to wash away sins. During Kumbh Mela, millions of devotees gather here for the sacred bath.",
        "architecture": "The ghat features stone steps leading down to the river, with several temples and shrines along the banks. The area is well-maintained and provides facilities for pilgrims.",
        "timings": "24 Hours (Open all day)"
    },
    "kal_bhairav": {
        "name": get_text("kal_bhairav"),
        "description": "Temple of Kal Bhairav, the fierce form of Lord Shiva",
        "history": "Kal Bhairav Temple is dedicated to Kal Bhairav, a fierce form of Lord Shiva. The temple is believed to be very ancient and is known for its powerful deity. Kal Bhairav is considered the guardian of Ujjain and is worshipped for protection.",
        "importance": "Kal Bhairav is believed to be the guardian deity of Ujjain. Devotees visit this temple to seek protection from evil forces and to overcome obstacles in life. The temple is especially significant for those seeking courage and strength.",
        "architecture": "The temple features a traditional structure with a black stone idol of Kal Bhairav. The deity is depicted in a fierce form, and the temple atmosphere is intense and powerful.",
        "timings": "6:00 AM - 9:00 PM (Daily)"
    }
}

with col1:
    st.markdown(f"""
    <div class="place-card fade-in">
        <div class="place-icon">🏛️</div>
        <div class="place-title">{temple_data["mahakaleshwar"]["name"]}</div>
        <div class="place-desc">{temple_data["mahakaleshwar"]["description"]}</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🏛️ View Mahakaleshwar Details", key="mahakaleshwar_btn"):
        st.session_state.selected_temple = "mahakaleshwar"
        st.rerun()
    
    st.markdown(f"""
    <div class="place-card fade-in">
        <div class="place-icon">🌊</div>
        <div class="place-title">{temple_data["ram_ghat"]["name"]}</div>
        <div class="place-desc">{temple_data["ram_ghat"]["description"]}</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🌊 View Ram Ghat Details", key="ram_ghat_btn"):
        st.session_state.selected_temple = "ram_ghat"
        st.rerun()

with col2:
    st.markdown(f"""
    <div class="place-card fade-in">
        <div class="place-icon">🕉️</div>
        <div class="place-title">{temple_data["harsiddhi"]["name"]}</div>
        <div class="place-desc">{temple_data["harsiddhi"]["description"]}</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🕉️ View Harsiddhi Details", key="harsiddhi_btn"):
        st.session_state.selected_temple = "harsiddhi"
        st.rerun()
    
    st.markdown(f"""
    <div class="place-card fade-in">
        <div class="place-icon">⚡</div>
        <div class="place-title">{temple_data["kal_bhairav"]["name"]}</div>
        <div class="place-desc">{temple_data["kal_bhairav"]["description"]}</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("⚡ View Kal Bhairav Details", key="kal_bhairav_btn"):
        st.session_state.selected_temple = "kal_bhairav"
        st.rerun()

# Temple Details Section
if "selected_temple" in st.session_state:
    temple = temple_data[st.session_state.selected_temple]
    
    st.markdown("---")
    st.markdown(f"## {temple['name']}")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image(temple["image"], width=400, caption=temple["name"])
    
    with col2:
        st.markdown(f"### {get_text('temple_history')}")
        st.write(temple["history"])
        
        st.markdown(f"### {get_text('temple_importance')}")
        st.write(temple["importance"])
    
    st.markdown(f"### {get_text('temple_architecture')}")
    st.write(temple["architecture"])
    
    st.markdown(f"### {get_text('temple_timings')}")
    st.write(temple["timings"])
    
    if st.button(get_text("close")):
        del st.session_state.selected_temple
        st.rerun()

# Call to Action
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem;">
    <h2>🚀 Ready to Experience Smart Simhastha?</h2>
    <p style="font-size: 1.1rem; margin: 1rem 0;">Navigate through the sacred city with AI-powered assistance</p>
</div>
""", unsafe_allow_html=True)
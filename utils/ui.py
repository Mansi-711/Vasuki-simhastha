import streamlit as st
from utils.translations import get_text


def ensure_session_defaults() -> None:
    if "role" not in st.session_state:
        st.session_state.role = "Guest"
    if "language" not in st.session_state:
        st.session_state.language = "English"
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""


def render_topbar(title: str = None) -> None:
    ensure_session_defaults()
    if title is None:
        title = get_text("home_title")
    
    # Professional top navigation
    st.markdown("""
    <style>
    .top-nav {
        background: linear-gradient(135deg, #ff6f00, #ff8f00);
        padding: 1rem 2rem;
        border-radius: 0 0 20px 20px;
        box-shadow: 0 4px 20px rgba(255, 111, 0, 0.3);
        margin-bottom: 2rem;
    }
    .nav-title {
        color: white;
        font-size: 1.8rem;
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .nav-subtitle {
        color: rgba(255,255,255,0.9);
        font-size: 0.9rem;
        margin-top: 0.2rem;
    }
    </style>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([4, 1, 1])
    
    with col1:
        st.markdown(f"""
        <div class="top-nav">
            <div class="nav-title">{title}</div>
            <div class="nav-subtitle">🕉️ Simhastha 2028 - Divine Journey with Technology</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        languages = [
            "English","हिंदी","मराठी","ਪੰਜਾਬੀ","ગુજરાતી","ಕನ್ನಡ","മലയാളം","தமிழ்","తెలుగు",
            "ଓଡ଼ିଆ","অসমীয়া","বাংলা","मैथिली","कश्मीरी","Dogri","Sindhi","Konkani","Manipuri"
        ]
        current_idx = languages.index(st.session_state.language) if st.session_state.language in languages else 0
        st.session_state.language = st.selectbox("🌐", languages, index=current_idx, label_visibility="collapsed")
    
    with col3:
        st.markdown("### 🕉️")



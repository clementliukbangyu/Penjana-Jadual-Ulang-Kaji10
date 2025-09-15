import streamlit as st
import random

# -------------------------
# Subjects List (16 only)
# -------------------------
subjects = [
    "Bahasa Melayu",
    "English",
    "Chinese",
    "Science",
    "Mathematics",
    "Sejarah",
    "Geografi",
    "Account",
    "Pendidikan Seni Visual",
    "Sains Komputer",
    "Pendidikan Moral",
    "Pendidikan Islam",
    "Additional Mathematics",
    "Physics",
    "Biologi",
    "Chemistry"
]

# -------------------------
# Categories (still allow all subjects)
# -------------------------
categories = ["Tingkatan 1-3", "Sastera", "Sains"]

# -------------------------
# Streamlit Page Config
# -------------------------
st.set_page_config(page_title="Subject Scheduler", layout="centered")

# -------------------------
# Custom Dark Background with Moving Elements (CSS + Animation)
# -------------------------
st.markdown(
    """
    <style>
    body {
        background-color: #0d1117;
        color: white;
    }
    .stApp {
        background: radial-gradient(circle at top left, #0d1117, #000000);
        animation: backgroundMove 10s infinite alternate;
    }
    @keyframes backgroundMove {
        0% { background-position: 0% 50%; }
        100% { background-position: 100% 50%; }
    }
    .title {
        font-size: 2.2em;
        font-weight: bold;
        text-align: center;
        color: #58a6ff;
    }
    .category {
        font-size: 1.2em;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .stMultiSelect, .stSelectbox {
        background: #161b22 !important;
        color: white !important;
        border-radius: 10px;
    }
    div[data-baseweb="button"] {
        background-color: #21262d !important;
        color: #58a6ff !important;
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------------
# Title
# -------------------------
st.markdown('<div class="title">📚 Subject Scheduler</div>', unsafe_allow_html=True)

# -------------------------
# Category Selection
# -------------------------
st.markdown('<div class="category">Choose a Category:</div>', unsafe_allow_html=True)
category = st.selectbox("", categories)

st.write(f"✅ You selected **{category}**. You can still choose any subject below.")

# -------------------------
# Subject Selection with Buttons
# -------------------------
st.markdown('<div class="category">Choose Subjects:</div>', unsafe_allow_html=True)

# Session state for subjects
if "selected_subjects" not in st.session_state:
    st.session_state.selected_subjects = []

# Dropdown for subjects
selected_subjects = st.multiselect(
    "Select subjects",
    subjects,
    default=st.session_state.selected_subjects
)

# Buttons
col1, col2 = st.columns(2)
with col1:
    if st.button("Select All"):
        st.session_state.selected_subjects = subjects
        st.rerun()
with col2:
    if st.button("Clear All"):
        st.session_state.selected_subjects = []
        st.rerun()

# Update session state
st.session_state.selected_subjects = selected_subjects

# -------------------------
# Display Final Selection
# -------------------------
if st.session_state.selected_subjects:
    st.success("You have selected: " + ", ".join(st.session_state.selected_subjects))
else:
    st.warning("No subjects selected yet.")

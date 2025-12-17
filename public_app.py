import streamlit as st
import json
import os

# Page Config
st.set_page_config(page_title="User Portal", layout="wide")

# Custom CSS for Design
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 20px; background-color: #4CAF50; color: white; }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        text-align: center;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# Load Data
try:
    with open("data.json", "r") as f:
        data = json.load(f)
except:
    st.error("No data found. Please update via Admin App first.")
    st.stop()

st.title("🚀 Welcome to My App")
st.markdown("---")

col1, col2, col3 = st.columns(3)

# --- Slot 1: Contact ---
with col1:
    st.markdown('<div class="card"><h3>📱 Contact Us</h3>', unsafe_allow_html=True)
    st.write(f"📸 **Insta:** {data['insta']}")
    st.write(f"✈️ **Telegram:** {data['telegram']}")
    st.write(f"💬 **WhatsApp:** {data['whatsapp']}")
    st.markdown('</div>', unsafe_allow_html=True)

# --- Slot 2: GetFile ---
with col2:
    st.markdown('<div class="card"><h3>📥 Get File</h3>', unsafe_allow_html=True)
    file_path = os.path.join("uploads", data['filename'])
    if data['filename'] and os.path.exists(file_path):
        with open(file_path, "rb") as file:
            st.download_button(
                label=f"Download {data['filename']}",
                data=file,
                file_name=data['filename'],
                mime="application/octet-stream"
            )
    else:
        st.info("No file available yet.")
    st.markdown('</div>', unsafe_allow_html=True)

# --- Slot 3: SetupVideo ---
with col3:
    st.markdown('<div class="card"><h3>🎥 Setup Video</h3>', unsafe_allow_html=True)
    if data['video_url']:
        st.video(data['video_url'])
    else:
        st.info("Video coming soon!")
    st.markdown('</div>', unsafe_allow_html=True)

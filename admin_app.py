import streamlit as st
import json
import os

# Create uploads directory if it doesn't exist
if not os.path.exists("uploads"):
    os.makedirs("uploads")

st.title("🛠 Admin Dashboard")
st.write("Update your public app content below.")

# Load existing data
try:
    with open("data.json", "r") as f:
        data = json.load(f)
except:
    data = {"insta": "", "telegram": "", "whatsapp": "", "video_url": "", "filename": ""}

# --- Section 1: Contact Info ---
st.subheader("1. Contact Details")
insta = st.text_input("Instagram ID", data['insta'])
tele = st.text_input("Telegram ID", data['telegram'])
wa = st.text_input("WhatsApp Number", data['whatsapp'])

# --- Section 2: File Upload ---
st.subheader("2. Public File (GetFile)")
uploaded_file = st.file_uploader("Upload a file for users")
if uploaded_file:
    with open(os.path.join("uploads", uploaded_file.name), "wb") as f:
        f.write(uploaded_file.getbuffer())
    data['filename'] = uploaded_file.name
    st.success(f"File '{uploaded_file.name}' uploaded!")

# --- Section 3: Setup Video ---
st.subheader("3. Video Link")
video_url = st.text_input("YouTube/Video URL", data['video_url'])

if st.button("Save All Changes"):
    data.update({"insta": insta, "telegram": tele, "whatsapp": wa, "video_url": video_url})
    with open("data.json", "w") as f:
        json.dump(data, f)
    st.balloons()
    st.success("Public App Updated!")

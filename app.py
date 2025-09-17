# app.py
import streamlit as st
import json
import os
from datetime import datetime, timezone
import numpy as np

from matching import compute_match_scores

PROFILE_FILE = "profiles.json"

if not os.path.exists(PROFILE_FILE):
    with open(PROFILE_FILE, "w") as f:
        json.dump([], f)

def load_profiles():
    with open(PROFILE_FILE, "r") as f:
        return json.load(f)

def save_profile(profile):
    profiles = load_profiles()
    profiles.append(profile)
    with open(PROFILE_FILE, "w") as f:
        json.dump(profiles, f, indent=2)

# ===== UI =====
st.set_page_config(page_title="Hackathon Teammate Matchmaker", page_icon="🤝")
st.title("🤝 Hackathon Teammate Matchmaker")
st.write("Fill your profile — we’ll find your perfect teammates!")

with st.form("profile_form"):
    name = st.text_input("Your Name*", placeholder="Alice Chen")
    email = st.text_input("Your Email*", placeholder="you@gmail.com")
    skills = st.text_input("Your Skills (comma-separated)*", placeholder="Python, ML, React, Data Analysis")
    needed = st.text_input("Skills You Need from Teammates*", placeholder="UI/UX, DevOps, Frontend, Mobile Dev")
    submitted = st.form_submit_button("🚀 Find Teammates")

    if submitted:
        
        if not name.strip() or not email.strip() or not skills.strip() or not needed.strip():
            st.error("❌ All fields are required!")
            st.stop()

        # Prepare profile
        profile = {
            "name": name.strip(),
            "email": email.strip(),
            "skills": [s.strip() for s in skills.split(",") if s.strip()],
            "needed_skills": [n.strip() for n in needed.split(",") if n.strip()],
            "timestamp": str(datetime.now(timezone.utc))
        }

        # Save
        save_profile(profile)
        st.success("✅ Profile saved! Scroll down to see your top matches.")


        profiles = load_profiles()
        if len(profiles) < 2:
            st.info("👥 Not enough users yet. Invite friends to join!")
            st.stop()

        scores = compute_match_scores(profiles)
        current_idx = len(profiles) - 1

        # Get top 3 matches (skip low scores)
        top_matches = np.argsort(scores[current_idx])[::-1]
        top_matches = [i for i in top_matches if scores[current_idx][i] > 0.1][:3]

        if not top_matches:
            st.warning("😕 No strong matches found. Try adjusting your skills or needed skills.")
            st.stop()

       
        st.subheader("📬 Your Top Matches")
        match_found = False

        for idx in top_matches:
            match = profiles[idx]
        
            if match["email"] == email:
                continue

            match_found = True
            with st.expander(f"🌟 {match['name']} (Match Score: {scores[current_idx][idx]:.2f})"):
                st.write(f"**📧 Email**: `{match['email']}`")
                st.write(f"**🛠️ Their Skills**: {', '.join(match['skills'])}")
                st.write(f"**🔍 They’re Looking For**: {', '.join(match['needed_skills'])}")
                st.write("👉 Copy their email and send them a friendly message to team up!")

        if match_found:
            st.balloons()
        else:
            st.info("📭 No valid matches to show. Try again later or invite more people!")


if st.checkbox("Show all profiles (debug)"):
    st.json(load_profiles())
import streamlit as st
from ui import apply_ui
from google import genai
import pandas as pd
import re

# Apply UI
apply_ui()

# ---------------- LOGIN ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🚀 Smart Placement Preparation Agent")
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.success("Login successful ✅")
            st.rerun()
        else:
            st.error("Invalid credentials ❌")

    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Settings")
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

menu = st.sidebar.radio("Navigation", [
    "Dashboard",
    "AI Resume Matcher"
])

# ---------------- DASHBOARD ----------------
if menu == "Dashboard":
    st.title("📊 Dashboard Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Resumes", "12")

    with col2:
        st.metric("Match Score", "85%")

    with col3:
        st.metric("Suggestions", "5")

# ---------------- AI RESUME MATCHER ----------------
elif menu == "AI Resume Matcher":
    st.title("📄 Smart Resume Matcher")

    jd_input = st.text_area("Enter Job Description")
    resume_file = st.text_area("Paste Resume Content")

    if st.button("Analyze Match"):

        if jd_input == "" or resume_file == "":
            st.warning("Please provide JD and resume")

        elif api_key == "":
            st.error("Enter API Key in sidebar")

        else:
            try:
                # ✅ PROMPT (correct)
                prompt = f"""
You are an AI Resume Analyzer.

Analyze the job description and resume.

Job Description:
{jd_input}

Resume:
{resume_file}

Give output in format:
Score: <number>
Matched Skills: <skills>
Missing Skills: <skills>
Suggestions: <tips>
"""

                # ✅ GEMINI CALL
                client = genai.Client(api_key=api_key)

                response = client.models.generate_content(
                    model="gemini-1.5-flash-latest",
                    contents=prompt
                )

                result = response.text

                # ✅ OUTPUT
                st.subheader("📊 Analysis Result")
                st.write(result)

            except Exception as e:
                st.error(f"Error: {e}")
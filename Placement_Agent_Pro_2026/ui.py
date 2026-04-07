import streamlit as st

def apply_ui():

    st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617, #0f172a);
}

/* Headings */
h1, h2, h3 {
    color: #38bdf8 !important;
    text-shadow: 0 0 10px #38bdf8;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(90deg, #06b6d4, #6366f1);
    color: white !important;
    border-radius: 12px !important;
    padding: 10px !important;
    border: none !important;
    box-shadow: 0 0 10px #06b6d4;
    transition: 0.3s;
}

div.stButton > button:hover {
    box-shadow: 0 0 25px #6366f1;
    transform: scale(1.05);
}

/* Input */
input, textarea {
    border-radius: 10px !important;
    background-color: rgba(255,255,255,0.05) !important;
    color: white !important;
}

/* Glass effect */
.block-container {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(12px);
    border-radius: 15px;
    padding: 20px;
}

//* Animation */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Apply to headings */
h1, h2 {
    animation: fadeIn 1s ease-in-out;
}

/* Apply to buttons */
div.stButton {
    animation: fadeIn 1.2s ease-in-out;
}

/* Apply to inputs */
input, textarea {
    animation: fadeIn 1.4s ease-in-out;
}
</style>
""", unsafe_allow_html=True)
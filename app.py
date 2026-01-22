import streamlit as st
import google.generativeai as genai
import time

# ==============================
# 🔐 PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="Gemini Decision Copilot",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Gemini Decision Copilot")
st.caption("Turn complex questions into clear decisions using Gemini")

# ==============================
# 🔑 GOOGLE API KEY (SECURE)
# ==============================
# The API key is NOT hardcoded.
# It is read securely from Streamlit Secrets.

try:
    GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
except KeyError:
    st.error("❌ GOOGLE_API_KEY not found in Streamlit secrets.")
    st.stop()

genai.configure(api_key=GOOGLE_API_KEY)

# ==============================
# 🧠 LOAD GEMINI MODEL
# ==============================
@st.cache_resource
def load_model():
    return genai.GenerativeModel("gemini-1.5-flash")

model = load_model()

# ==============================
# 🏆 DECISION COPILOT PROMPT
# ==============================
DECISION_SYSTEM_PROMPT = """
You are a Decision Copilot.

Your task is to help the user MAKE A DECISION.

Rules:
- Be concise and structured
- Avoid long explanations
- Always give a clear recommendation

Output STRICTLY in this format:

KEY FACTORS:
- List 3–5 key factors

OPTIONS ANALYSIS:
Option 1:
- Pros
- Cons

Option 2:
- Pros
- Cons

RISKS & UNCERTAINTIES:
- List key risks

FINAL RECOMMENDATION:
- One clear recommendation with reasoning

CONFIDENCE LEVEL:
- High / Medium / Low with one sentence justification
"""

# ==============================
# 🖥️ UI INPUT
# ==============================
st.subheader("🔍 Enter Your Decision Question")

query = st.text_area(
    "",
    placeholder="e.g. Should I choose Computer Science or Data Science for my career?",
    height=120
)

max_words = st.slider(
    "Max response length (words)",
    min_value=150,
    max_value=500,
    value=300,
    step=50
)

run = st.button("🚀 Get Decision")

# ==============================
# 🛡️ DEMO SAFETY (FREE TIER)
# ==============================
if "requests" not in st.session_state:
    st.session_state.requests = 0

MAX_REQUESTS = 5  # prevents abuse & saves quota

# ==============================
# ⚙️ RUN GEMINI
# ==============================
if run:
    if not query.strip():
        st.warning("Please enter a decision question.")
        st.stop()

    if st.session_state.requests >= MAX_REQUESTS:
        st.warning("⚠️ Demo limit reached. Please try again later.")
        st.stop()

    st.session_state.requests += 1

    final_prompt = f"""
{DECISION_SYSTEM_PROMPT}

USER DECISION:
{query}

IMPORTANT:
- Keep total output under {max_words} words
- Avoid repetition
"""

    with st.spinner("Gemini is analyzing your decision..."):
        try:
            response = model.generate_content(final_prompt)
            time.sleep(0.5)
            st.success("✅ Decision Ready")
            st.markdown(response.text)
        except Exception as e:
            st.error("❌ Gemini API error. Please try again later.")

# ==============================
# ℹ️ FOOTER
# ==============================
st.markdown("---")
st.caption(
    "⚠️ Educational decision-support tool. "
    "Built using the official Gemini API for hackathon demonstration."
)

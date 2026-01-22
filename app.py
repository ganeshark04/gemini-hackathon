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
# 🔑 API KEY (SAFE)
# ==============================
try:
    GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
    genai.configure(api_key=GOOGLE_API_KEY)
    api_available = True
except Exception:
    api_available = False

# ==============================
# 🧠 LOAD MODEL
# ==============================
@st.cache_resource
def load_model():
    return genai.GenerativeModel("gemini-1.5-flash")

model = load_model() if api_available else None

# ==============================
# 🏆 SYSTEM PROMPT
# ==============================
SYSTEM_PROMPT = """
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
# 🖥️ UI
# ==============================
st.subheader("🔍 Enter Your Decision Question")

query = st.text_area(
    "",
    placeholder="e.g. Should I choose Computer Science or Data Science for my career?",
    height=120
)

max_words = st.slider(
    "Max response length (words)",
    150, 500, 300, 50
)

demo_mode = st.checkbox(
    "🧪 Demo mode (use sample Gemini output)",
    value=not api_available
)

run = st.button("🚀 Get Decision")

# ==============================
# 🧪 DEMO OUTPUT
# ==============================
def show_demo_output():
    st.markdown("""
### KEY FACTORS:
- Personal interest in theory vs applied work
- Long-term career flexibility
- Job market demand
- Learning curve and math intensity

### OPTIONS ANALYSIS:
**Computer Science**
- Pros: Strong fundamentals, wide career options, software engineering roles
- Cons: More theory, competitive field

**Data Science**
- Pros: High demand, data-driven roles, applied problem solving
- Cons: Requires strong statistics, domain knowledge

### RISKS & UNCERTAINTIES:
- Job market trends may change
- Personal interests may evolve

### FINAL RECOMMENDATION:
- Choose **Computer Science** if you want long-term flexibility and strong fundamentals.
- Choose **Data Science** if you enjoy analytics, statistics, and applied problem-solving.

### CONFIDENCE LEVEL:
- Medium — depends on individual strengths and interests.
""")

# ==============================
# ⚙️ RUN LOGIC
# ==============================
if run:
    if not query.strip():
        st.warning("Please enter a decision question.")
        st.stop()

    if demo_mode:
        st.info("🧪 Demo mode enabled. Showing sample Gemini output.")
        show_demo_output()
    else:
        try:
            final_prompt = f"""
{SYSTEM_PROMPT}

USER DECISION:
{query}

IMPORTANT:
- Keep output under {max_words} words
"""
            with st.spinner("Gemini is analyzing your decision..."):
                response = model.generate_content(final_prompt)
                time.sleep(0.5)

            st.success("✅ Gemini Decision Generated")
            st.markdown(response.text)

        except Exception:
            st.warning("⚠️ Gemini API unavailable. Switching to demo output.")
            show_demo_output()

# ==============================
# ℹ️ FOOTER
# ==============================
st.markdown("---")
st.caption(
    "⚠️ Educational decision-support tool. "
    "Built using the official Gemini API for hackathon demonstration. "
    "Demo-mode fallback included for API quota limitations."
)


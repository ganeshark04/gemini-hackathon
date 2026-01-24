import streamlit as st
import google.generativeai as genai
import time

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="Gemini Assumption Breaker",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Gemini Assumption Breaker")
st.caption("An AI that challenges hidden assumptions behind your beliefs and plans")

# ==============================
# API KEY (SAFE)
# ==============================
try:
    GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
    genai.configure(api_key=GOOGLE_API_KEY)
    api_available = True
except Exception:
    api_available = False

# ==============================
# LOAD MODEL
# ==============================
@st.cache_resource
def load_model():
    return genai.GenerativeModel("gemini-1.5-flash")

model = load_model() if api_available else None

# ==============================
# SYSTEM PROMPT (CORE INTELLIGENCE)
# ==============================
SYSTEM_PROMPT = """
You are an Assumption-Breaking Reasoning AI.

Your job is NOT to give advice.
Your job is to uncover hidden assumptions and test how fragile they are.

Rules:
- Think critically
- Challenge beliefs respectfully
- Focus on reasoning, not motivation
- Be structured and concise

Output STRICTLY in this format:

IDENTIFIED ASSUMPTIONS:
- List 3–5 hidden assumptions

ASSUMPTION STRENGTH:
- Assumption 1: Strong / Medium / Weak (one-line reason)
- Assumption 2: Strong / Medium / Weak
- Assumption 3: Strong / Medium / Weak

WHAT IF ASSUMPTIONS FAIL?
- Scenario 1
- Scenario 2

RISK INSIGHTS:
- Which assumption is most dangerous and why

REFRAMED RECOMMENDATION:
- A smarter way to think about this belief or plan

CONFIDENCE LEVEL:
- High / Medium / Low with one sentence explanation
"""

# ==============================
# UI
# ==============================
st.subheader("🔍 Enter a belief, plan, or assumption")

user_input = st.text_area(
    "",
    placeholder="e.g. I believe choosing Data Science is safer than Computer Science in 2026.",
    height=120
)

demo_mode = st.checkbox(
    "🧪 Demo mode (use sample Gemini output)",
    value=not api_available
)

run = st.button("🔎 Break Assumptions")

# ==============================
# DEMO OUTPUT
# ==============================
def show_demo_output():
    st.markdown("""
### IDENTIFIED ASSUMPTIONS:
- Data Science job demand will continue to grow steadily
- Computer Science roles will decline due to automation
- Specialization is safer than flexibility

### ASSUMPTION STRENGTH:
- Data Science demand growth: Medium — current demand is high, but saturation risk exists
- CS job decline: Weak — CS roles are evolving, not disappearing
- Specialization is safer: Medium — depends on adaptability

### WHAT IF ASSUMPTIONS FAIL?
- Data Science becomes oversaturated, increasing competition
- Computer Science expands into new domains like AI systems and infrastructure

### RISK INSIGHTS:
- The most dangerous assumption is that Computer Science roles will decline, as this may cause missed opportunities.

### REFRAMED RECOMMENDATION:
- Instead of choosing based on perceived safety, focus on building adaptable skills that apply to both CS and Data Science.

### CONFIDENCE LEVEL:
- Medium — outcomes strongly depend on individual interests and ability to adapt.
""")

# ==============================
# MAIN LOGIC
# ==============================
if run:
    if not user_input.strip():
        st.warning("Please enter a belief or assumption.")
        st.stop()

    if demo_mode:
        st.info("🧪 Demo mode enabled. Showing sample Gemini reasoning.")
        show_demo_output()
    else:
        try:
            final_prompt = f"""
{SYSTEM_PROMPT}

USER BELIEF OR PLAN:
{user_input}
"""
            with st.spinner("Gemini is analyzing hidden assumptions..."):
                response = model.generate_content(final_prompt)
                time.sleep(0.5)

            st.success("✅ Assumptions Analyzed")
            st.markdown(response.text)

        except Exception:
            st.warning("⚠️ Gemini API unavailable. Switching to demo output.")
            show_demo_output()

# ==============================
# FOOTER
# ==============================
st.markdown("---")
st.caption(
    "⚠️ Educational reasoning tool. "
    "Built using the official Gemini API. "
    "Demo-mode fallback included for API quota limitations."
)

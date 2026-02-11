import streamlit as st
from auditor import analyze_code
from engine import RefactorEngine

st.set_page_config(page_title="Refactor Engine AI", layout="wide")

st.title("🛡️ Hybrid Refactoring Engine")
st.markdown("### AI Diagnosis • Deterministic Execution • Efficiency Scoring")

# --- 1. CONFIGURATION ---
with st.sidebar:
    st.header("⚙️ Control Panel")
    language = st.selectbox("Language", ["Python", "JavaScript", "Java", "C++"])
    opt_type = st.radio(
        "Optimization Goal",
        ["Readability & Clean Code", "Performance (Time Complexity)", "Memory Efficiency (Space)", "Security Hardening"]
    )
    st.info("The Unit Testing module has been disabled for this demo.")

# --- 2. LAYOUT SETUP (Side-by-Side) ---
# We define the columns FIRST so we can put content in them later
col1, col2 = st.columns([1, 1])

# LEFT COLUMN: Input
with col1:
    st.subheader("📝 Source Code")
    code_input = st.text_area("Paste your code here:", height=500, key="source_code")

# BUTTON (Full Width)
analyze_click = st.button("🚀 Analyze & Refactor Code", type="primary", use_container_width=True)

# --- 3. EXECUTION LOGIC ---
if analyze_click:
    if not code_input:
        st.warning("Please paste some code first.")
    else:
        # STEP A: AI PLANNER
        with st.spinner("🧠 AI Architect is analyzing code structure..."):
            plan = analyze_code(code_input, opt_type, language)
            
            # Error Handling
            if "error" in plan:
                if "Language Mismatch" in plan['error']:
                    st.error("🚨 " + plan['error'])
                    st.info(f"👉 **Tip:** Go to the Sidebar and switch the language to match your code.")
                else:
                    st.error(plan['error'])
                st.stop()
        
        # STEP B: ENGINE EXECUTION
        with st.spinner("⚙️ Engine is applying regex patches..."):
            engine = RefactorEngine(code_input)
            new_code, logs = engine.apply_updates(plan)

        # --- DISPLAY RESULTS ---

        # 1. SCORES & METRICS (Displayed Below the Columns)
        st.divider()
        st.subheader("📊 Efficiency Analysis")
        
        # Safe Score Extraction
        raw_scores = plan.get("scores", {})
        if not isinstance(raw_scores, dict): raw_scores = {}
        
        try:
            orig = int(raw_scores.get('original', 0))
            new = int(raw_scores.get('refactored', 0))
        except:
            orig, new = 0, 0
        
        delta_val = new - orig

        # Metrics Layout
        m_col1, m_col2, m_col3 = st.columns([1, 1, 2])
        m_col1.metric("Original Score", f"{orig}/100")
        m_col2.metric("Refactored Score", f"{new}/100", delta=delta_val)
        m_col3.info(f"**Architect's Notes:**\n\n{plan.get('explanation', 'No notes provided.')}")

        # 2. REFACTORED CODE (TARGETING THE RIGHT COLUMN)
        # This is the fix: We go back to 'col2' to display the output
        with col2:
            st.subheader("✨ Refactored Code")
            st.code(new_code, language=language.lower())
import streamlit as st
from auditor import analyze_code
from engine import RefactorEngine

# Note: We removed 'tester' import as requested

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

# --- 2. INPUT ---
col1, col2 = st.columns([1, 1])
with col1:
    st.subheader("📝 Source Code")
    code_input = st.text_area("Paste your code here:", height=400)

# --- 3. EXECUTION ---
# Place button in the main area
if st.button("🚀 Analyze & Refactor Code", type="primary", use_container_width=True):
    if not code_input:
        st.warning("Please paste some code first.")
    else:
        # STEP A: AI PLANNER
        with st.spinner("🧠 AI Architect is analyzing code structure..."):
            plan = analyze_code(code_input, opt_type, language)
            if "error" in plan:
                # Check if it's our specific language error to show a helpful tip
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

        # --- DASHBOARD UI ---
        
        # 1. SCORES
        st.divider()
        st.subheader("📊 Efficiency Analysis")
        
        scores = plan.get("scores", {"original": 0, "refactored": 0})
        s1, s2, s3 = st.columns(3)
        
        # Calculate improvement
        orig_score = scores.get('original', 0)
        new_score = scores.get('refactored', 0)
        delta = new_score - orig_score
        
        s1.metric("Original Score", f"{orig_score}/100", delta=None)
        s2.metric("Refactored Score", f"{new_score}/100", delta=f"+{delta} improvement")
        
        # 2. EXPLANATION
        with s3:
            st.info(f"**Architect's Notes:**\n\n{plan.get('explanation', 'No details provided.')}")

        # 3. CODE COMPARISON
        with col2:
            st.subheader("✨ Refactored Code")
            st.code(new_code, language=language.lower())
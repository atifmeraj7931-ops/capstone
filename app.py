import streamlit as st
import time
from utils import process_code

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Code Refactorer",
    page_icon="🤖",
    layout="wide"
)

# --- Header Section ---
st.title("🤖 AI-Powered Code Refactoring Tool")
st.markdown("""
Refactor your code automatically with AI.  
**Select an optimization goal** to tell the AI what matters most.
""")
st.divider()

# --- Sidebar Controls ---
with st.sidebar:
    st.header("⚙️ Configuration")
    language = st.selectbox(
        "Programming Language",
        ["Python", "JavaScript", "Java", "C++", "Go", "Rust"]
    )
    
    optimization_goal = st.radio(
        "Optimization Goal",
        [
            "⚡ Performance (Time Complexity)",
            "💾 Memory Efficiency (Space)",
            "📖 Readability & Clean Code",
            "🛡️ Security Hardening"
        ]
    )
    
    st.info("💡 Tip: 'Performance' will focus on Big O notation, while 'Readability' focuses on PEP8/Styles.")

# --- Main Input Area ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 Input Code")
    code_input = st.text_area(
        "Paste your code below:", 
        height=400, 
        placeholder="def my_function():\n    pass"
    )

# --- Logic & Output ---
if st.button("✨ Refactor Code", type="primary"):
    if not code_input:
        st.warning("Please paste some code first!")
    else:
        # Show a progress spinner while AI thinks
        with st.spinner("🤖 Analyzing complexity and refactoring..."):
            
            # Call the AI function from utils.py
            result = process_code(code_input, language, optimization_goal)
            
            # Simulate a small delay for dramatic effect (optional)
            time.sleep(1)

        # Error Handling
        if "error" in result:
            st.error(f"An error occurred: {result['error']}")
        else:
            # --- Results Display ---
            
            # 1. Score Cards
            st.subheader("📊 Performance Scorecard")
            m1, m2, m3 = st.columns(3)
            
            original_score = result['original_code_score']
            new_score = result['refactored_code_score']
            delta = new_score - original_score
            
            m1.metric("Original Score", f"{original_score}/100")
            m2.metric("Refactored Score", f"{new_score}/100", f"+{delta}", delta_color="normal")
            m3.metric("Goal Achieved", optimization_goal.split(" ")[1]) # Grabs the word "Performance", etc.
            
            st.divider()

            # 2. Code Comparison
            st.subheader("📝 Code Comparison")
            
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**Original Code**")
                st.code(code_input, language=language.lower())
            
            with c2:
                st.markdown("**Refactored Code**")
                st.code(result['refactored_code'], language=language.lower())

            # 3. Detailed Analysis
            st.divider()
            st.subheader("💡 AI Analysis & Improvements")
            
            with st.expander("See detailed changes", expanded=True):
                st.markdown(f"**Complexity Analysis:** {result['complexity_analysis']}")
                st.markdown("**Changes Applied:**")
                for change in result['changes_made']:
                    st.write(f"- {change}")

# --- Footer ---
st.markdown("---")
st.caption("Built for College Project Demo • ")
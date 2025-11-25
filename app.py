"""
Recovery Aid Finder - Main Entry Point
A smart, user-friendly recovery assistant powered by AI.
"""

import streamlit as st
from config import Config
from utils.session_manager import initialize_session_state

# Page configuration
st.set_page_config(
    page_title=Config.APP_TITLE,
    page_icon=Config.APP_ICON,
    layout=Config.PAGE_LAYOUT,
    initial_sidebar_state="collapsed"
)

# Initialize session state
initialize_session_state()

# Main welcome page
st.title(f"{Config.APP_ICON} {Config.APP_TITLE}")
st.markdown("### Welcome to Your Personal Recovery Assistant")

st.markdown("""
---

**Recovery Aid Finder** helps gym-goers and fitness enthusiasts understand and recover from minor injuries and soreness effectively.

Get personalized, evidence-based recovery recommendations powered by AI in minutes.

---

### 🚀 How It Works

1. **Answer Questions**: Tell us about your pain and symptoms
2. **Get AI Analysis**: Our virtual physiotherapist analyzes your input
3. **Receive Recommendations**: Get immediate, actionable recovery advice

---

### ✨ What You'll Get

- **Immediate Recovery Steps**: Specific exercises with instructions
- **Prevention Strategies**: Stop future injuries before they happen
- **Professional Guidance**: Know when to see a doctor
- **Educational Insights**: Understand why the injury happened

---
""")

# Call to action
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.info("👈 **Click on 'Landing' in the sidebar to get started!**")

st.markdown("---")

# Disclaimer
with st.expander("⚠️ Important Disclaimer"):
    st.markdown("""
    **Medical Disclaimer**: This application provides general fitness recovery information and is not a substitute for professional medical advice, diagnosis, or treatment.
    
    - Always seek the advice of your physician or qualified health provider with any questions you may have regarding a medical condition
    - Never disregard professional medical advice or delay seeking it because of something you have read here
    - If you think you may have a medical emergency, call your doctor or emergency services immediately
    
    This tool is designed to help with **minor fitness-related discomfort** and provide guidance on when to seek professional help.
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray; font-size: 0.9em;'>"
    "Made with ❤️ for fitness enthusiasts | "
    f"Version 2.0 | {Config.ENVIRONMENT.title()} Mode"
    "</div>",
    unsafe_allow_html=True
)

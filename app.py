"""
Landing Page - Recovery Aid Finder
Professional landing page with value proposition and call-to-action.
"""

import streamlit as st
from config import Config
from utils.session_manager import initialize_session_state

# Page configuration
st.set_page_config(
    page_title=f"Home - {Config.APP_TITLE}",
    page_icon=Config.APP_ICON,
    layout=Config.PAGE_LAYOUT,
)

# Initialize session
initialize_session_state()

# Scroll to top - more robust approach
import streamlit.components.v1 as components
components.html(
    """
    <script>
        var body = window.parent.document.querySelector(".main");
        console.log(body);
        body.scrollTop = 0;
    </script>
    """,
    height=0,
)

# Custom CSS for modern design
st.markdown("""
<style>
    .hero-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 1rem;
    }
    .hero-subtitle {
        font-size: 1.3rem;
        opacity: 0.95;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin-bottom: 1rem;
    }
    .how-it-works-step {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        text-align: center;
    }
    .step-number {
        background: #667eea;
        color: white;
        width: 50px;
        height: 50px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .testimonial {
        background: #fff;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        font-style: italic;
        margin-bottom: 1rem;
    }
    .cta-button {
        background: #667eea;
        color: white;
        padding: 1rem 3rem;
        font-size: 1.2rem;
        font-weight: bold;
        border-radius: 50px;
        text-align: center;
        text-decoration: none;
        display: inline-block;
    }
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown(f"""
<div class="hero-section">
    <div class="hero-title">{Config.APP_ICON} Recovery Aid Finder</div>
    <div class="hero-subtitle">
        Stop guessing. Start recovering.<br>
        Get personalized, AI-powered recovery advice for fitness injuries in minutes.
    </div>
</div>
""", unsafe_allow_html=True)

# Call to Action Button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("🚀 Start Free Assessment", use_container_width=True, type="primary"):
        st.switch_page("pages/2_📋_Assessment.py")

st.markdown("---")

# Problem/Solution Section
st.markdown("### 🎯 The Problem We Solve")
st.markdown("""
Gym-goers and fitness enthusiasts often don't know how to handle minor injuries or soreness effectively. 
This leads to:
- **Delayed recovery** from improper treatment
- **Worsened conditions** from continuing to train incorrectly
- **Expensive doctor visits** for minor issues
- **Lost training time** and missed fitness goals
""")

st.markdown("### ✨ Our Solution")
st.markdown("""
An intelligent recovery assistant that analyzes your symptoms and provides immediate, evidence-based 
recommendations tailored to your specific situation.
""")

st.markdown("---")

# How It Works Section
st.markdown("## 🔄 How It Works")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="how-it-works-step">
        <div class="step-number">1</div>
        <h4>Describe Your Pain</h4>
        <p>Answer simple questions about your symptoms, pain level, and activity context.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="how-it-works-step">
        <div class="step-number">2</div>
        <h4>AI Analysis</h4>
        <p>Our virtual physiotherapist analyzes your inputs using evidence-based practices.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="how-it-works-step">
        <div class="step-number">3</div>
        <h4>Get Recommendations</h4>
        <p>Receive personalized recovery steps, exercises, and prevention strategies.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Benefits Section
st.markdown("## 💪 Why Choose Recovery Aid Finder?")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h4>⚡ Instant Results</h4>
        <p>Get recovery advice in minutes, not days. No waiting for appointments.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-card">
        <h4>🎓 Evidence-Based</h4>
        <p>Recommendations follow modern recovery frameworks and physiotherapy principles.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-card">
        <h4>🎯 Personalized</h4>
        <p>Advice tailored to your specific symptoms, activity level, and injury history.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h4>📚 Educational</h4>
        <p>Learn why injuries happen and how to prevent them in the future.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-card">
        <h4>🏥 Safety First</h4>
        <p>Detects red flags and recommends professional help when needed.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-card">
        <h4>💰 Cost-Effective</h4>
        <p>Free first assessment. Know when you need a doctor vs. when you can self-manage.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Testimonials Section
st.markdown("## 💬 What Athletes Say")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="testimonial">
        "Helped me recover from knee pain after squats. The exercises were spot-on!"
        <br><strong>- Sarah M.</strong>, Fitness Enthusiast
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="testimonial">
        "Finally understood why my shoulder kept hurting. Prevention tips were game-changing."
        <br><strong>- Mike T.</strong>, Recreational Athlete
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="testimonial">
        "Saved me a trip to the physio for minor hamstring tightness. Super helpful!"
        <br><strong>- Alex K.</strong>, Runner
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# FAQ Section
st.markdown("## ❓ Frequently Asked Questions")

with st.expander("Is this a replacement for seeing a doctor?"):
    st.write("""
    No. This tool is designed for **minor fitness-related injuries and soreness**. 
    We help you understand your symptoms and provide recovery guidance, but we also 
    detect red flags that require professional medical attention and clearly recommend 
    when you should see a healthcare provider.
    """)

with st.expander("How accurate are the recommendations?"):
    st.write("""
    Our AI is trained on evidence-based physiotherapy principles and modern recovery 
    frameworks like PEACE & LOVE. However, AI advice is general guidance. For serious 
    or persistent issues, always consult a licensed healthcare professional.
    """)

with st.expander("How much does it cost?"):
    st.write("""
    Your **first assessment is completely free**. Subsequent assessments require a 
    small fee to cover AI processing costs. This helps us keep the service sustainable 
    while remaining affordable.
    """)

with st.expander("What types of injuries can you help with?"):
    st.write("""
    We specialize in common **fitness and sports-related issues**:
    - Muscle soreness and tightness
    - Joint pain (knee, shoulder, elbow, etc.)
    - Minor strains and sprains
    - Overuse injuries
    - Movement-related discomfort
    
    We do NOT diagnose or treat serious medical conditions, traumatic injuries, 
    or conditions requiring imaging/surgery.
    """)

with st.expander("How long does an assessment take?"):
    st.write("""
    Most users complete the questionnaire in **3-5 minutes**. The AI generates 
    your personalized recovery plan in under 30 seconds.
    """)

st.markdown("---")

# Final CTA
st.markdown("## 🎯 Ready to Start Your Recovery?")
st.markdown("#### Get personalized recovery advice in under 5 minutes")

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("🚀 Begin Assessment Now", use_container_width=True, type="primary", key="cta_bottom"):
        st.switch_page("pages/2_📋_Assessment.py")

st.markdown("---")

# Disclaimer Footer
with st.expander("⚠️ Medical Disclaimer & Terms"):
    st.markdown("""
    **Important Legal Notice**
    
    This application provides general fitness recovery information and educational content. 
    It is NOT a substitute for professional medical advice, diagnosis, or treatment.
    
    **You agree that:**
    - This tool is for informational purposes only
    - You will seek professional medical advice for serious or persistent symptoms
    - We are not liable for any outcomes resulting from following the advice provided
    - You are responsible for your own health decisions
    
    **Always consult a qualified healthcare provider** if you:
    - Have severe pain or swelling
    - Experience persistent symptoms lasting more than a week
    - Have any red flag symptoms (numbness, inability to bear weight, fever, etc.)
    - Are unsure about the severity of your condition
    
    By using this service, you acknowledge and accept these terms.
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray; font-size: 0.9em; padding: 2rem 0;'>"
    f"Recovery Aid Finder | Powered by AI | {Config.ENVIRONMENT.title()} Mode<br>"
    "Made with ❤️ for fitness enthusiasts worldwide"
    "</div>",
    unsafe_allow_html=True
)

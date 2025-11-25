"""
Payment Page - Premium Access
Handles payment for additional assessments (freemium model).
"""

import streamlit as st
from config import Config
from utils.session_manager import initialize_session_state, get_session_data

# Page configuration
st.set_page_config(
    page_title=f"Upgrade - {Config.APP_TITLE}",
    page_icon=Config.APP_ICON,
    layout="centered",
)

# Initialize session
initialize_session_state()

# Custom CSS
st.markdown("""
<style>
    .pricing-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 2rem 0;
    }
    .price {
        font-size: 3rem;
        font-weight: 800;
        margin: 1rem 0;
    }
    .feature-list {
        background: white;
        padding: 2rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .feature-item {
        padding: 0.5rem 0;
        border-bottom: 1px solid #eee;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.title("🔓 Unlock Unlimited Assessments")

st.markdown("---")

# Pricing section
st.markdown("""
<div class="pricing-card">
    <h2>Premium Access</h2>
    <div class="price">$9.99/month</div>
    <p>Get unlimited recovery assessments</p>
</div>
""", unsafe_allow_html=True)

# Features comparison
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🆓 Free Plan")
    st.markdown("""
    <div class="feature-list">
        <div class="feature-item">✅ 1 free assessment</div>
        <div class="feature-item">✅ AI-powered recommendations</div>
        <div class="feature-item">✅ Red flag detection</div>
        <div class="feature-item">❌ Unlimited assessments</div>
        <div class="feature-item">❌ Progress tracking</div>
        <div class="feature-item">❌ PDF download</div>
        <div class="feature-item">❌ Priority support</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("### 💎 Premium Plan")
    st.markdown("""
    <div class="feature-list">
        <div class="feature-item">✅ Unlimited assessments</div>
        <div class="feature-item">✅ AI-powered recommendations</div>
        <div class="feature-item">✅ Red flag detection</div>
        <div class="feature-item">✅ Track multiple injuries</div>
        <div class="feature-item">✅ Progress tracking (soon)</div>
        <div class="feature-item">✅ PDF download (soon)</div>
        <div class="feature-item">✅ Priority support</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Payment integration (stub)
st.markdown("### 💳 Payment Details")

if Config.ENABLE_PAYMENT:
    # Future: Actual Stripe integration
    st.info("🚧 Payment integration coming soon!")
    st.markdown("""
    We're currently setting up secure payment processing with Stripe.
    
    **Coming Soon:**
    - Secure credit card processing
    - Subscription management
    - Instant access after payment
    - Money-back guarantee
    """)
else:
    st.warning("⚠️ Payment processing is currently disabled (development mode)")
    st.markdown("""
    **For testing purposes:**
    
    In production, this page will integrate with Stripe for secure payments.
    
    **Payment flow will include:**
    1. Select subscription plan
    2. Enter payment details (Stripe hosted form)
    3. Secure processing
    4. Instant access to premium features
    5. Email confirmation and receipt
    """)
    
    # Development bypass
    if Config.ENVIRONMENT == "development":
        st.markdown("---")
        st.markdown("**Developer Mode: Bypass Payment**")
        
        if st.button("🔓 Enable Premium (Dev Mode Only)", type="primary"):
            st.session_state.has_paid = True
            st.success("Premium access enabled! You can now use unlimited assessments.")
            st.balloons()
            
            if st.button("Continue to Assessment"):
                st.switch_page("pages/2_📋_Assessment.py")

st.markdown("---")

# FAQ
st.markdown("### ❓ Frequently Asked Questions")

with st.expander("How does the subscription work?"):
    st.write("""
    - **Monthly billing** at $9.99/month
    - **Cancel anytime** - no long-term commitment
    - **Unlimited assessments** for active subscription period
    - **Automatic renewal** unless cancelled
    """)

with st.expander("Is my payment information secure?"):
    st.write("""
    Yes! We use **Stripe** for payment processing, which is:
    - PCI DSS Level 1 certified (highest security standard)
    - Used by millions of businesses worldwide
    - Never exposes your card details to our servers
    
    We never store your credit card information directly.
    """)

with st.expander("What if I'm not satisfied?"):
    st.write("""
    We offer a **7-day money-back guarantee**:
    - Try premium features risk-free
    - Cancel within 7 days for a full refund
    - No questions asked
    
    Contact support@recoveryaid.com for refund requests.
    """)

with st.expander("Can I upgrade or downgrade later?"):
    st.write("""
    Yes! You can:
    - **Upgrade** to premium anytime
    - **Cancel** subscription anytime (access until end of billing period)
    - **Reactivate** cancelled subscription anytime
    
    Manage your subscription from your account dashboard (coming soon).
    """)

with st.expander("Do you offer team or gym subscriptions?"):
    st.write("""
    Yes! Contact us at team@recoveryaid.com for:
    - **Team plans** for training groups
    - **Gym partnerships** for facility-wide access
    - **Corporate wellness** programs
    
    Volume discounts available for 5+ users.
    """)

st.markdown("---")

# Action buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("🏠 Return Home", use_container_width=True):
        st.switch_page("pages/1_🏠_Landing.py")

with col2:
    if st.button("📧 Contact Support", use_container_width=True):
        st.info("Email: support@recoveryaid.com")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray; font-size: 0.9em;'>"
    "Secure payment processing powered by Stripe<br>"
    "Your privacy and security are our top priority"
    "</div>",
    unsafe_allow_html=True
)

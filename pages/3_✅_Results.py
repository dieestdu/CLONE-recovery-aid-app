"""
Results Page - Display AI-Generated Recovery Recommendations
Shows personalized recovery advice and professional referrals if needed.
"""

import streamlit as st
from config import Config
from models.user_input import UserSymptoms
from utils.session_manager import (
    initialize_session_state,
    get_form_data,
    can_access_results,
    mark_assessment_complete,
    is_assessment_completed,
    clear_form_data
)
from utils.validators import validate_complete_assessment, check_for_emergency_symptoms
from utils.ai_handler import get_recovery_advice, get_fallback_advice

# Page configuration
st.set_page_config(
    page_title=f"Results - {Config.APP_TITLE}",
    page_icon=Config.APP_ICON,
    layout="wide",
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

# Custom CSS
st.markdown("""
<style>
    .symptom-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin-bottom: 1.5rem;
    }
    .advice-section {
        background: white;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin-bottom: 1.5rem;
    }
    .urgent-warning {
        background: #fff3cd;
        border-left: 4px solid #ff6b6b;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
    }
    .success-box {
        background: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Check if user can access results (freemium logic)
if not can_access_results(Config.FREE_ASSESSMENT_LIMIT):
    st.warning("🔒 You've used your free assessment. Please upgrade to continue.")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("💳 Upgrade Now", use_container_width=True, type="primary"):
            st.switch_page("pages/4_💳_Payment.py")
    with col2:
        if st.button("🏠 Return Home", use_container_width=True):
            st.switch_page("pages/1_🏠_Landing.py")
    st.stop()

# Validate that assessment is complete
form_data = st.session_state.get("form_data", {})
is_valid, missing_fields = validate_complete_assessment(form_data)

if not is_valid:
    st.error("⚠️ Assessment incomplete. Please complete all required fields.")
    st.write("Missing fields:", ", ".join(missing_fields))
    if st.button("⬅️ Back to Assessment"):
        st.switch_page("pages/2_📋_Assessment.py")
    st.stop()

# Header
st.title(f"{Config.APP_ICON} Your Recovery Plan")

# Check for emergency symptoms
is_emergency, urgent_symptoms = check_for_emergency_symptoms(form_data)

if is_emergency:
    st.markdown("""
    <div class="urgent-warning">
        <h3>🚨 URGENT: Seek Medical Attention</h3>
        <p>Based on your symptoms, we recommend seeing a healthcare professional as soon as possible.</p>
        <p><strong>Concerning symptoms detected:</strong></p>
    </div>
    """, unsafe_allow_html=True)
    
    for symptom in urgent_symptoms:
        st.error(f"• {symptom}")
    
    st.markdown("---")
    st.markdown("""
    **What to do next:**
    1. Contact your doctor or visit an urgent care facility
    2. Explain these symptoms clearly to the medical professional
    3. Avoid activities that worsen the symptoms until evaluated
    
    The recommendations below are for informational purposes only. Professional evaluation takes priority.
    """)
    st.markdown("---")

# Display symptom summary
st.markdown("### 📋 Assessment Summary")

# Consolidated summary in single card
summary_parts = []

# User profile
name = get_form_data('name')
user_line = f"{name}, " if name else ""
user_line += f"{get_form_data('age', '?')} years old, {get_form_data('gender', 'Not specified')}"
if get_form_data('primary_exercise') != 'No training':
    user_line += f" | {get_form_data('primary_exercise')} ({get_form_data('training_years', 'N/A')}, {get_form_data('weekly_frequency', 'N/A')})"
summary_parts.append(f"**User:** {user_line}")

# Pain location
body_part = get_form_data('body_part', 'Not specified')
specific_part = get_form_data('specific_part')
location_line = f"{body_part}"
if specific_part:
    location_line += f" - {specific_part}"
location_line += f" ({get_form_data('pain_side', 'Not specified')})"
summary_parts.append(f"**Location:** {location_line}")

# Pain character & severity
pain_types = get_form_data('pain_types', [])
pain_line = ', '.join(pain_types) if pain_types else 'Not specified'
pain_line += f" | Severity: {get_form_data('pain_severity', '?')}/10"
progression = get_form_data('pain_progression')
if progression:
    pain_line += f" | {progression}"
summary_parts.append(f"**Pain:** {pain_line}")

# Timing
timing_line = f"{get_form_data('pain_duration', 'Not specified')}"
occurrence = get_form_data('pain_occurrence', [])
if occurrence:
    timing_line += f" | Occurs: {', '.join(occurrence)}"
summary_parts.append(f"**Timing:** {timing_line}")

# Activity & triggers
activity = get_form_data('activity_context', 'Not specified')
activity_desc = get_form_data('activity_description')
if activity_desc:
    activity += f" - {activity_desc[:100]}..." if len(activity_desc) > 100 else f" - {activity_desc}"
summary_parts.append(f"**Activity:** {activity}")

movement_triggers = get_form_data('movement_triggers', [])
if movement_triggers:
    summary_parts.append(f"**Triggers:** {', '.join(movement_triggers)}")

# Pain modifiers
pain_worse = get_form_data('pain_worse_with', [])
pain_better = get_form_data('pain_better_with', [])
if pain_worse:
    summary_parts.append(f"**⬆️ Worse with:** {', '.join(pain_worse)}")
if pain_better:
    summary_parts.append(f"**⬇️ Better with:** {', '.join(pain_better)}")

# Impact
impact = get_form_data('functional_impact', 'Not specified')
summary_parts.append(f"**Impact:** {impact}")

# Generate the consolidated summary
st.markdown(f"""
<div class="symptom-card">
    <p>{'</p><p>'.join(summary_parts)}</p>
</div>
""", unsafe_allow_html=True)

# Additional Details - ALL written inputs
st.markdown("### 📝 Additional Details")

col5, col6 = st.columns(2)

with col5:
    # Relief methods attempted
    relief_methods = get_form_data('relief_methods', [])
    if relief_methods:
        st.markdown(f"""
        <div class="symptom-card">
            <h4>💊 Relief Methods Tried</h4>
            <p>{', '.join(relief_methods)}</p>
            {f"<p><strong>Effectiveness:</strong> {get_form_data('relief_effectiveness')}</p>" if get_form_data('relief_effectiveness') else ""}
        </div>
        """, unsafe_allow_html=True)
    
    # Pain localization (DOMS check)
    pain_loc = get_form_data('pain_localization')
    if pain_loc:
        st.markdown(f"""
        <div class="symptom-card">
            <h4>📍 Pain Pattern</h4>
            <p>{pain_loc}</p>
            {f"<p><em>{get_form_data('doms_improvement')}</em></p>" if get_form_data('doms_improvement') and get_form_data('doms_improvement') != "Not applicable" else ""}
        </div>
        """, unsafe_allow_html=True)

with col6:
    # Red flags
    red_flags = get_form_data('red_flags', [])
    if red_flags and red_flags != ['No']:
        st.markdown(f"""
        <div class="symptom-card">
            <h4>🚨 Red Flag Symptoms</h4>
            <p>{', '.join(red_flags)}</p>
            {f"<p><em>{get_form_data('other_red_flags')}</em></p>" if get_form_data('other_red_flags') else ""}
        </div>
        """, unsafe_allow_html=True)
    
    # Previous injuries
    prev_inj = get_form_data('previous_injuries')
    if prev_inj == "Yes":
        injury_details = get_form_data('injury_details')
        st.markdown(f"""
        <div class="symptom-card">
            <h4>📅 Previous Injuries</h4>
            <p>{injury_details if injury_details else "Yes, similar issues before"}</p>
        </div>
        """, unsafe_allow_html=True)

# Written text inputs expandable section
with st.expander("📄 View All Written Input Details"):
    details_to_show = []
    
    # Collect all "Other" text fields
    if get_form_data('other_exercise'):
        details_to_show.append(f"**Other Exercise Type:** {get_form_data('other_exercise')}")
    if get_form_data('other_pain_occurrence'):
        details_to_show.append(f"**Other Pain Timing:** {get_form_data('other_pain_occurrence')}")
    if get_form_data('other_pain_worse'):
        details_to_show.append(f"**Other Pain Aggravator:** {get_form_data('other_pain_worse')}")
    if get_form_data('other_pain_better'):
        details_to_show.append(f"**Other Pain Reliever:** {get_form_data('other_pain_better')}")
    if get_form_data('other_activity'):
        details_to_show.append(f"**Other Activity:** {get_form_data('other_activity')}")
    if get_form_data('activity_description'):
        details_to_show.append(f"**Activity Description:** {get_form_data('activity_description')}")
    if get_form_data('other_movement_trigger'):
        details_to_show.append(f"**Other Movement Trigger:** {get_form_data('other_movement_trigger')}")
    if get_form_data('other_relief'):
        details_to_show.append(f"**Other Relief Method:** {get_form_data('other_relief')}")
    if get_form_data('other_red_flags'):
        details_to_show.append(f"**Other Red Flag Symptoms:** {get_form_data('other_red_flags')}")
    if get_form_data('additional_notes'):
        details_to_show.append(f"**Additional Notes:** {get_form_data('additional_notes')}")
    
    if details_to_show:
        for detail in details_to_show:
            st.markdown(detail)
    else:
        st.info("No additional written details provided.")

st.markdown("---")

# Generate AI recommendations if not already done
if not st.session_state.get("recovery_advice"):
    with st.spinner("🤖 Analyzing your symptoms and generating personalized recommendations..."):
        try:
            # Build UserSymptoms model with all enhanced fields
            symptoms = UserSymptoms(
                # User Profile
                name=get_form_data('name'),
                gender=get_form_data('gender'),
                age=get_form_data('age'),
                primary_exercise=get_form_data('primary_exercise'),
                training_years=get_form_data('training_years'),
                weekly_frequency=get_form_data('weekly_frequency'),
                
                # Body Part & Pain Location
                body_part=get_form_data('body_part'),
                specific_part=get_form_data('specific_part'),
                pain_side=get_form_data('pain_side'),
                pain_types=get_form_data('pain_types', []),
                clicking_with_pain=get_form_data('clicking_with_pain'),
                
                # Pain Details & Modifiers
                pain_severity=get_form_data('pain_severity', 5),
                pain_occurrence=get_form_data('pain_occurrence', []),
                pain_duration=get_form_data('pain_duration'),
                other_pain_occurrence=get_form_data('other_pain_occurrence'),
                pain_worse_with=get_form_data('pain_worse_with', []),
                pain_better_with=get_form_data('pain_better_with', []),
                pain_progression=get_form_data('pain_progression'),
                
                # Movement & Activity
                activity_context=get_form_data('activity_context'),
                activity_description=get_form_data('activity_description'),
                movement_triggers=get_form_data('movement_triggers', []),
                
                # Relief & Impact
                relief_methods=get_form_data('relief_methods', []),
                relief_effectiveness=get_form_data('relief_effectiveness'),
                pain_localization=get_form_data('pain_localization'),
                doms_improvement=get_form_data('doms_improvement'),
                functional_impact=get_form_data('functional_impact'),
                
                # Red Flags & History
                red_flags=get_form_data('red_flags', []),
                other_red_flags=get_form_data('other_red_flags'),
                previous_injuries=get_form_data('previous_injuries'),
                injury_details=get_form_data('injury_details'),
                additional_notes=get_form_data('additional_notes')
            )
            
            # Get AI advice
            success, advice, error = get_recovery_advice(symptoms)
            
            if success:
                st.session_state.recovery_advice = advice
                # Mark assessment as complete and increment count
                if not is_assessment_completed():
                    mark_assessment_complete()
            else:
                st.error(f"⚠️ {error}")
                st.warning("Using fallback recommendations...")
                # Show fallback advice
                st.markdown(get_fallback_advice())
                
                if st.button("🔄 Try Again"):
                    st.rerun()
                st.stop()
                
        except Exception as e:
            st.error(f"Error creating assessment: {str(e)}")
            st.warning("Using fallback recommendations...")
            st.markdown(get_fallback_advice())
            st.stop()

# Display AI recommendations
advice = st.session_state.recovery_advice

if advice:
    # Professional referral warning (if needed)
    if advice.professional_referral:
        # Extract the reason from raw response if it's Option 2 format
        reason_text = ""
        if "because" in advice.raw_response.lower():
            # Try to extract the explanation after "because"
            import re
            match = re.search(r'because\s+(.+?)(?=\.|They will|$)', advice.raw_response, re.IGNORECASE | re.DOTALL)
            if match:
                reason_text = match.group(1).strip()
        
        # Build warning HTML
        warning_html = f"""
        <div class="urgent-warning">
            <h3>⚕️ Professional Consultation Recommended</h3>
            <p><strong>Urgency Level:</strong> {advice.referral_urgency}</p>
        """
        
        if reason_text:
            warning_html += f"<p><strong>Reason:</strong> {reason_text}</p>"
        
        warning_html += """
            <p>We advise consulting a healthcare professional for proper evaluation.</p>
        </div>
        """
        
        st.markdown(warning_html, unsafe_allow_html=True)
        st.markdown("---")
    
    # Display full AI recommendations with all details
    st.markdown("### 🏥 Your Recovery Recommendations")
    
    # Show the complete AI response with formatting
    st.markdown(advice.raw_response)
    
    st.markdown("---")
    
    # Success message
    st.markdown("""
    <div class="success-box">
        <h4>✅ Recovery Plan Generated Successfully</h4>
        <p>Follow these recommendations and monitor your progress. If symptoms persist or worsen, consult a healthcare professional.</p>
    </div>
    """, unsafe_allow_html=True)

# Action buttons
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🔄 Start New Assessment", use_container_width=True):
        clear_form_data()
        st.switch_page("pages/2_📋_Assessment.py")

with col2:
    if st.button("🏠 Return Home", use_container_width=True):
        st.switch_page("pages/1_🏠_Landing.py")

with col3:
    # Future: Download PDF functionality
    st.button("📥 Download PDF (Coming Soon)", use_container_width=True, disabled=True)

# Educational footer
st.markdown("---")
with st.expander("📚 Understanding Your Recovery"):
    st.markdown("""
    **General Recovery Principles:**
    
    1. **Listen to Your Body**: Pain is a signal. Respect it, but don't fear it.
    
    2. **Progressive Overload**: Gradually increase activity as symptoms improve.
    
    3. **Consistency Matters**: Regular, gentle movement is often better than complete rest.
    
    4. **Address Root Causes**: Don't just treat symptoms - fix movement patterns and imbalances.
    
    5. **Patience is Key**: Tissue healing takes time. Rushing recovery often leads to setbacks.
    
    **When to Seek Professional Help:**
    - Symptoms persist beyond 1-2 weeks despite following recommendations
    - Pain intensifies or new symptoms develop
    - You experience any red flag symptoms
    - You're unsure about the safety of any recommendation
    
    **Resources:**
    - Find a certified physiotherapist: [Your local directory]
    - Learn more about modern recovery frameworks: [Educational links]
    - Join our community: [Future feature]
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray; font-size: 0.9em;'>"
    "Recovery Aid Finder | AI-Powered Recovery Recommendations<br>"
    "Not a substitute for professional medical advice"
    "</div>",
    unsafe_allow_html=True
)

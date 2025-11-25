"""
Assessment Page - Multi-Step Questionnaire
Collects user symptoms through a structured, progressive form.
"""

import streamlit as st
from config import Config
from utils.session_manager import (
    initialize_session_state,
    get_current_step,
    set_current_step,
    next_step,
    previous_step,
    get_progress_percentage,
    update_form_data,
    get_form_data,
    validate_step_data
)

# Page configuration
st.set_page_config(
    page_title=f"Assessment - {Config.APP_TITLE}",
    page_icon=Config.APP_ICON,
    layout="centered",
)

# Initialize session
initialize_session_state()

# Custom CSS
st.markdown("""
<style>
    .progress-container {
        margin-bottom: 2rem;
    }
    .step-title {
        color: #667eea;
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    .step-description {
        color: #666;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .nav-buttons {
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.title(f"{Config.APP_ICON} Recovery Assessment")

# Progress Bar
current_step = get_current_step()
total_steps = 5
progress = get_progress_percentage(total_steps)

st.markdown(f"**Step {current_step} of {total_steps}**")
st.progress(progress / 100)
st.markdown("---")

# SCREEN 1: Body Part and Pain Type
if current_step == 1:
    st.markdown('<div class="step-title">📍 Where does it hurt?</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">Tell us about the affected area and type of pain</div>', unsafe_allow_html=True)
    
    # Body part selection
    body_part = st.selectbox(
        "Select the body part:",
        options=Config.BODY_PARTS,
        index=Config.BODY_PARTS.index(get_form_data("body_part")) if get_form_data("body_part") else 0,
        key="body_part_select"
    )
    update_form_data("body_part", body_part)
    
    # Specific area for complex body parts
    specific_part = None
    if "Upper Back" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Traps", "Scapulae", "Lats", "Other"],
            key="specific_upper_back"
        )
    elif "Lower Back" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Center", "Left", "Right", "All Low Back"],
            key="specific_lower_back"
        )
    elif "Arm" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Biceps", "Triceps", "Forearm"],
            key="specific_arm"
        )
    elif "Thigh" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Quadriceps", "Hamstrings", "IT Band", "Adductors", "Abductors"],
            key="specific_thigh"
        )
    elif "Lower Leg" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Calf", "Shin"],
            key="specific_leg"
        )
    elif "Foot & Ankle" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Achilles", "Heel", "Arch"],
            key="specific_foot"
        )
    
    update_form_data("specific_part", specific_part)
    
    # Pain type selection
    st.markdown("**How would you describe the pain?** (Select all that apply)")
    pain_types = st.multiselect(
        "Pain characteristics:",
        options=Config.PAIN_TYPES,
        default=get_form_data("pain_types", []),
        key="pain_types_select"
    )
    update_form_data("pain_types", pain_types)
    
    # Follow-up for clicking/popping
    if "Clicking/popping sound (with or without pain)" in pain_types:
        clicking_with_pain = st.radio(
            "Is the clicking/popping accompanied by pain?",
            ["Yes", "No"],
            key="clicking_pain"
        )
        update_form_data("clicking_with_pain", clicking_with_pain)

# SCREEN 2: Severity and Timing
elif current_step == 2:
    st.markdown('<div class="step-title">📊 Pain Details</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">Help us understand the severity and timing</div>', unsafe_allow_html=True)
    
    # Pain severity
    pain_severity = st.slider(
        "**Rate your pain severity (1-10):**",
        min_value=1,
        max_value=10,
        value=get_form_data("pain_severity", 5),
        help="1 = Barely noticeable | 5 = Interferes with activities | 10 = Unbearable",
        key="pain_severity_slider"
    )
    update_form_data("pain_severity", pain_severity)
    
    # Visual pain scale
    if pain_severity <= 3:
        st.info("😊 Mild pain - Generally tolerable")
    elif pain_severity <= 6:
        st.warning("😐 Moderate pain - Noticeable discomfort")
    elif pain_severity <= 8:
        st.error("😣 Severe pain - Significantly limiting")
    else:
        st.error("🚨 Critical pain - Immediate attention may be needed")
    
    # When does it hurt
    st.markdown("**When does the pain occur?** (Select all that apply)")
    pain_occurrence = st.multiselect(
        "Pain timing:",
        options=Config.PAIN_OCCURRENCE,
        default=get_form_data("pain_occurrence", []),
        key="pain_occurrence_select"
    )
    update_form_data("pain_occurrence", pain_occurrence)
    
    # Other occurrence
    if "Other (specify)" in pain_occurrence:
        other_occurrence = st.text_input(
            "Please specify:",
            value=get_form_data("other_pain_occurrence", ""),
            key="other_occurrence_text"
        )
        update_form_data("other_pain_occurrence", other_occurrence)
    
    # When did it start
    pain_duration = st.selectbox(
        "**When did the pain start?**",
        options=Config.PAIN_DURATION,
        index=Config.PAIN_DURATION.index(get_form_data("pain_duration")) if get_form_data("pain_duration") else 0,
        key="pain_duration_select"
    )
    update_form_data("pain_duration", pain_duration)

# SCREEN 3: Activity Context
elif current_step == 3:
    st.markdown('<div class="step-title">🏋️ Activity Context</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">What were you doing when it happened?</div>', unsafe_allow_html=True)
    
    # Activity type
    activity_context = st.selectbox(
        "**What activity caused or worsens the discomfort?**",
        options=Config.ACTIVITY_TYPES,
        index=Config.ACTIVITY_TYPES.index(get_form_data("activity_context")) if get_form_data("activity_context") else 0,
        key="activity_context_select"
    )
    update_form_data("activity_context", activity_context)
    
    # Detailed description
    activity_description = st.text_area(
        "**Describe the specific movement:**",
        value=get_form_data("activity_description", ""),
        placeholder="Example: 'Squatting with 80kg' or 'Running 5km on pavement' or 'Overhead press with dumbbells'",
        help="Be as specific as possible - this helps us give better advice",
        key="activity_description_text"
    )
    update_form_data("activity_description", activity_description)

# SCREEN 4: Relief and Impact
elif current_step == 4:
    st.markdown('<div class="step-title">💊 Relief & Impact</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">What have you tried and how has it affected you?</div>', unsafe_allow_html=True)
    
    # Relief methods
    st.markdown("**What have you tried for relief?** (Select all that apply)")
    relief_methods = st.multiselect(
        "Relief methods:",
        options=Config.RELIEF_METHODS,
        default=get_form_data("relief_methods", []),
        key="relief_methods_select"
    )
    update_form_data("relief_methods", relief_methods)
    
    # Effectiveness
    if relief_methods and "Nothing tried yet" not in relief_methods:
        relief_effectiveness = st.radio(
            "**How effective were these methods?**",
            ["Not effective at all", "Somewhat effective", "Very effective"],
            index=0 if not get_form_data("relief_effectiveness") else 
                  ["Not effective at all", "Somewhat effective", "Very effective"].index(get_form_data("relief_effectiveness")),
            key="relief_effectiveness_radio"
        )
        update_form_data("relief_effectiveness", relief_effectiveness)
    
    # DOMS differentiation
    st.markdown("---")
    pain_localization = st.radio(
        "**Is the pain localized to a specific area or spread across a muscle group?**",
        ["Localized to a specific joint or spot", "Generalized across a muscle group"],
        index=0 if not get_form_data("pain_localization") else 
              ["Localized to a specific joint or spot", "Generalized across a muscle group"].index(get_form_data("pain_localization")),
        key="pain_localization_radio"
    )
    update_form_data("pain_localization", pain_localization)
    
    # DOMS improvement check
    if pain_localization == "Generalized across a muscle group":
        doms_improvement = st.radio(
            "**Has the discomfort improved with light movement or rest?**",
            ["Yes, it feels better.", "No, it feels the same or worse."],
            key="doms_improvement_radio"
        )
        update_form_data("doms_improvement", doms_improvement)
    else:
        update_form_data("doms_improvement", "Not applicable")
    
    # Functional impact
    st.markdown("---")
    functional_impact = st.radio(
        "**How is the pain affecting your daily activities or workouts?**",
        ["Minimal impact", "I've had to modify my workouts", "I've stopped exercising altogether"],
        index=0 if not get_form_data("functional_impact") else 
              ["Minimal impact", "I've had to modify my workouts", "I've stopped exercising altogether"].index(get_form_data("functional_impact")),
        key="functional_impact_radio"
    )
    update_form_data("functional_impact", functional_impact)

# SCREEN 5: Red Flags and History
elif current_step == 5:
    st.markdown('<div class="step-title">🚨 Safety Check & History</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">Help us identify if you need immediate medical attention</div>', unsafe_allow_html=True)
    
    # Red flags
    st.markdown("**Have you experienced any of these symptoms?** (Select all that apply)")
    red_flags = st.multiselect(
        "Warning signs:",
        options=Config.RED_FLAGS,
        default=get_form_data("red_flags", []),
        key="red_flags_select",
        help="These symptoms may indicate you need professional medical evaluation"
    )
    update_form_data("red_flags", red_flags)
    
    # Other red flags
    if "Other unusual symptoms" in red_flags:
        other_red_flags = st.text_input(
            "Please describe the unusual symptoms:",
            value=get_form_data("other_red_flags", ""),
            key="other_red_flags_text"
        )
        update_form_data("other_red_flags", other_red_flags)
    
    # Previous injuries
    st.markdown("---")
    previous_injuries = st.radio(
        "**Have you had similar injuries in the past?**",
        ["Yes", "No"],
        index=0 if not get_form_data("previous_injuries") else 
              ["Yes", "No"].index(get_form_data("previous_injuries")),
        key="previous_injuries_radio"
    )
    update_form_data("previous_injuries", previous_injuries)
    
    # Injury details
    if previous_injuries == "Yes":
        injury_details = st.text_area(
            "Please describe your previous injuries:",
            value=get_form_data("injury_details", ""),
            placeholder="Example: 'Had similar knee pain 6 months ago after marathon training'",
            key="injury_details_text"
        )
        update_form_data("injury_details", injury_details)
    
    # Additional notes
    st.markdown("---")
    additional_notes = st.text_area(
        "**Anything else you'd like us to know?**",
        value=get_form_data("additional_notes", ""),
        placeholder="Any additional context about your pain, training, or medical history that might be relevant...",
        key="additional_notes_text"
    )
    update_form_data("additional_notes", additional_notes)

# Navigation buttons
st.markdown("---")
col1, col2, col3 = st.columns([1, 1, 1])

with col1:
    if current_step > 1:
        if st.button("⬅️ Back", use_container_width=True):
            previous_step()
            st.rerun()

with col3:
    if current_step < total_steps:
        # Validate current step before proceeding
        is_valid, error_msg = validate_step_data(current_step)
        
        if st.button("Next ➡️", use_container_width=True, type="primary"):
            if is_valid:
                next_step()
                st.rerun()
            else:
                st.error(error_msg)
    else:
        # Final step - submit
        if st.button("Get Recovery Advice 🎯", use_container_width=True, type="primary"):
            is_valid, error_msg = validate_step_data(current_step)
            
            if is_valid:
                # Navigate to results page
                st.switch_page("pages/3_✅_Results.py")
            else:
                st.error(error_msg)

# Help text
with st.expander("ℹ️ Need Help?"):
    st.markdown("""
    **Tips for accurate assessment:**
    - Be as specific as possible about your symptoms
    - Include details about what makes the pain better or worse
    - Mention any recent changes in training or activity
    - Don't worry if you're not sure about medical terms - describe it in your own words
    
    **Your privacy:** All information is processed securely and is not stored permanently.
    """)

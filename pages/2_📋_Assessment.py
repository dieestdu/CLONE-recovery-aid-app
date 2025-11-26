"""
Assessment Page - Enhanced Multi-Step Questionnaire (6 Screens)
Collects comprehensive user profile and symptoms through a structured, progressive form.
"""

import streamlit as st
from config import Config
from utils.session_manager import (
    initialize_session_state,
    get_current_step,
    set_current_step,
    get_form_data,
    update_form_data,
    get_progress_percentage,
    validate_step_data,
    clear_form_data
)

# Page configuration
st.set_page_config(
    page_title=f"Assessment - {Config.APP_TITLE}",
    page_icon=Config.APP_ICON,
    layout="wide",
)

# Initialize session
initialize_session_state()

# Scroll to top on each step change - use current_step as key to force re-render
import streamlit.components.v1 as components
current_step = get_current_step()
components.html(
    f"""
    <script>
        var body = window.parent.document.querySelector(".main");
        if (body) {{
            body.scrollTop = 0;
        }}
    </script>
    <!-- Step: {current_step} -->
    """,
    height=0,
    key=f"scroll_top_{current_step}"
)

# Custom CSS
st.markdown("""
<style>
    .step-title {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 0.5rem;
    }
    .step-description {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .help-section {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        margin: 1.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.title("📋 Recovery Assessment")

# Progress Bar (current_step already retrieved above for scroll)
total_steps = 6  # 🔄 Updated from 5 to 6 screens
progress = get_progress_percentage(total_steps)

st.markdown(f"**Step {current_step} of {total_steps}**")
st.progress(progress / 100)
st.markdown("---")

# =============================================================================
# SCREEN 1: USER PROFILE (NEW)
# =============================================================================
if current_step == 1:
    st.markdown('<div class="step-title">👤 About You</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">Help us personalize your recovery recommendations</div>', unsafe_allow_html=True)
    
    # Name (optional for personalization)
    name = st.text_input(
        "Your name (optional)",
        value=get_form_data("name", ""),
        placeholder="John",
        help="Used to personalize your recommendations",
        key="name_input"
    )
    update_form_data("name", name if name else None)
    
    st.markdown("---")
    
    # Gender
    gender = st.radio(
        "**Gender** *",
        options=Config.GENDERS,
        index=Config.GENDERS.index(get_form_data("gender")) if get_form_data("gender") else 0,
        key="gender_radio",
        horizontal=True
    )
    update_form_data("gender", gender)
    
    # Age
    age = st.number_input(
        "**Age** *",
        min_value=13,
        max_value=120,
        value=get_form_data("age", 25),
        step=1,
        key="age_input"
    )
    update_form_data("age", age)
    
    st.markdown("---")
    
    # Primary exercise type
    primary_exercise = st.selectbox(
        "**What is your primary form of exercise or training?** *",
        options=Config.PRIMARY_EXERCISE_TYPES,
        index=Config.PRIMARY_EXERCISE_TYPES.index(get_form_data("primary_exercise")) if get_form_data("primary_exercise") else 0,
        key="primary_exercise_select"
    )
    update_form_data("primary_exercise", primary_exercise)
    
    # Other exercise type (if selected)
    if primary_exercise == "Other":
        other_exercise = st.text_input(
            "Please specify:",
            value=get_form_data("other_exercise", ""),
            key="other_exercise_text"
        )
        update_form_data("other_exercise", other_exercise)
    
    # Training years (hidden if "No training" selected)
    if primary_exercise != "No training":
        training_years = st.selectbox(
            "**How long have you been training?** *",
            options=Config.TRAINING_YEARS,
            index=Config.TRAINING_YEARS.index(get_form_data("training_years")) if get_form_data("training_years") else 0,
            key="training_years_select"
        )
        update_form_data("training_years", training_years)
        
        # Weekly frequency (hidden if "No training" selected)
        weekly_frequency = st.selectbox(
            "**How many times per week do you typically train?** *",
            options=Config.WEEKLY_FREQUENCY,
            index=Config.WEEKLY_FREQUENCY.index(get_form_data("weekly_frequency")) if get_form_data("weekly_frequency") else 0,
            key="weekly_frequency_select"
        )
        update_form_data("weekly_frequency", weekly_frequency)
    else:
        # Clear these fields if "No training" is selected
        update_form_data("training_years", "N/A")
        update_form_data("weekly_frequency", "N/A")
    
    # Help section
    with st.expander("ℹ️ Why we ask"):
        st.markdown("""
        **Your profile helps us provide better recommendations:**
        - **Age & Gender**: Affects recovery timelines and injury patterns
        - **Training type**: Different activities have different injury risks
        - **Experience level**: Beginners and advanced athletes need different approaches
        - **Frequency**: Helps us assess if you're overtraining or need deload
        """)

# =============================================================================
# SCREEN 2: BODY PART, PAIN LOCATION & TYPE
# =============================================================================
elif current_step == 2:
    st.markdown('<div class="step-title">📍 Where does it hurt?</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">Tell us about the affected area and type of pain</div>', unsafe_allow_html=True)
    
    # Body part selection
    body_part = st.selectbox(
        "**Which body part is affected?** *",
        options=Config.BODY_PARTS,
        index=Config.BODY_PARTS.index(get_form_data("body_part")) if get_form_data("body_part") else 0,
        key="body_part_select"
    )
    update_form_data("body_part", body_part)
    
    # Specific area (conditional based on body part)
    specific_part = None
    if body_part == "Knee":
        specific_part = st.selectbox(
            "Specify the area:",
            ["Front", "Behind", "Inner side", "Outer side", "Kneecap"],
            key="specific_knee"
        )
    elif body_part == "Shoulder":
        specific_part = st.selectbox(
            "Specify the area:",
            ["Front", "Top", "Back", "Rotator cuff area"],
            key="specific_shoulder"
        )
    elif "Hip" in body_part or "Groin" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Front (hip flexor)", "Side", "Back (glutes)", "Groin"],
            key="specific_hip"
        )
    elif body_part == "Elbow":
        specific_part = st.selectbox(
            "Specify the area:",
            ["Inner side", "Outer side", "Back (tricep)", "Front (bicep)"],
            key="specific_elbow"
        )
    elif "Lower Back" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Center", "Left side", "Right side", "Entire lower back"],
            key="specific_lower_back"
        )
    elif "Thigh" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Quadriceps", "Hamstrings", "IT Band", "Adductors", "Abductors"],
            key="specific_thigh"
        )
    elif "Lower Leg" in body_part or "Calf" in body_part or "Shin" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Calf", "Shin", "Achilles"],
            key="specific_leg"
        )
    elif "Foot" in body_part or "Ankle" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Heel", "Arch", "Ball of foot", "Toes", "Ankle"],
            key="specific_foot"
        )
    elif "Arm" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Biceps", "Triceps", "Forearm"],
            key="specific_arm"
        )
    elif "Hand" in body_part or "Wrist" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Wrist", "Palm", "Fingers", "Thumb"],
            key="specific_hand"
        )
    elif "Upper Back" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Traps", "Between shoulder blades", "Lats", "Scapulae"],
            key="specific_upper_back"
        )
    elif "Neck" in body_part or "Head" in body_part:
        specific_part = st.selectbox(
            "Specify the area:",
            ["Neck (front)", "Neck (back)", "Neck (side)", "Base of skull"],
            key="specific_neck"
        )
    
    update_form_data("specific_part", specific_part)
    
    st.markdown("---")
    
    # Pain side (NEW - Unilateral/Bilateral)
    pain_side = st.radio(
        "**Is the pain on one side or both sides?** *",
        options=Config.PAIN_SIDES,
        index=Config.PAIN_SIDES.index(get_form_data("pain_side")) if get_form_data("pain_side") else 0,
        key="pain_side_radio"
    )
    update_form_data("pain_side", pain_side)
    
    st.markdown("---")
    
    # Pain types
    pain_types = st.multiselect(
        "**What type of pain are you experiencing?** * (Select all that apply)",
        options=Config.PAIN_TYPES,
        default=get_form_data("pain_types", []),
        key="pain_types_select"
    )
    update_form_data("pain_types", pain_types)
    
    # Clicking/popping follow-up
    if "Clicking/popping" in pain_types:
        clicking_with_pain = st.radio(
            "Is the clicking/popping accompanied by pain?",
            ["Yes", "No"],
            key="clicking_pain"
        )
        update_form_data("clicking_with_pain", clicking_with_pain)
    
    st.markdown("---")
    
    # ADAPTIVE Movement Triggers based on body part (MOVED from Screen 4)
    # Determine which trigger list to show based on body part
    movement_trigger_options = []
    trigger_category = ""
    
    # Check body part categorization
    if body_part in ["Knee", "Hip & Groin", "Thigh (Quadriceps, Hamstrings, IT Band, Adductors, Abductors)", "Glutes", "Lower Leg (Calf, Shin)", "Foot & Ankle (Achilles, Heel, Arch)"]:
        movement_trigger_options = Config.LOWER_BODY_TRIGGERS
        trigger_category = "lower body"
    elif body_part in ["Shoulder", "Arm (Biceps, Triceps, Forearm)", "Elbow", "Hand & Wrist", "Upper Back (Traps, Scapulae, Lats)"]:
        movement_trigger_options = Config.UPPER_BODY_TRIGGERS
        trigger_category = "upper body"
    elif body_part in ["Lower Back (Center, Left, Right, All Low Back)", "Head & Neck"]:
        movement_trigger_options = Config.SPINE_TRIGGERS
        trigger_category = "spine/back"
    else:
        # Default to combined
        movement_trigger_options = Config.LOWER_BODY_TRIGGERS + Config.UPPER_BODY_TRIGGERS
        trigger_category = "general"
    
    
    if movement_trigger_options:
        # Filter saved triggers to only include those valid for current body part
        saved_triggers = get_form_data("movement_triggers", [])
        valid_defaults = [t for t in saved_triggers if t in movement_trigger_options]
        
        movement_triggers = st.multiselect(
            f"**Which {trigger_category} movements specifically cause pain?** (Select all that apply)",
            options=movement_trigger_options,
            default=valid_defaults,
            key="movement_triggers_select",
            help="Select the specific movements that reproduce or worsen your pain"
        )
        update_form_data("movement_triggers", movement_triggers)
        
        # Other movement trigger
        if "Other" in movement_triggers:
            other_movement = st.text_input(
                "Please specify other movements:",
                value=get_form_data("other_movement_trigger", ""),
                key="other_movement_trigger_text"
            )
            update_form_data("other_movement_trigger", other_movement)

# =============================================================================
# SCREEN 3: PAIN DETAILS & MODIFIERS (ENHANCED)
# =============================================================================
elif current_step == 3:
    st.markdown('<div class="step-title">📊 Pain Details</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">Help us understand the severity, timing, and patterns</div>', unsafe_allow_html=True)
    
    # Pain severity slider
    pain_severity = st.slider(
        "**How severe is your pain right now?** * (1 = minimal, 10 = excruciating)",
        min_value=1,
        max_value=10,
        value=get_form_data("pain_severity", 5),
        key="pain_severity_slider"
    )
    update_form_data("pain_severity", pain_severity)
    
    # Visual feedback for severity
    if pain_severity <= 3:
        st.success("Mild pain")
    elif pain_severity <= 6:
        st.warning("Moderate pain")
    elif pain_severity <= 8:
        st.error("Severe pain")
    else:
        st.error("Critical pain - Consider professional evaluation")
    
    st.markdown("---")
    
    # When pain occurs
    pain_occurrence = st.multiselect(
        "**When do you feel the pain?** * (Select all that apply)",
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
    
    # When pain started
    pain_duration = st.selectbox(
        "**When did the pain start?** *",
        options=Config.PAIN_DURATION,
        index=Config.PAIN_DURATION.index(get_form_data("pain_duration")) if get_form_data("pain_duration") else 0,
        key="pain_duration_select"
    )
    update_form_data("pain_duration", pain_duration)
    
    st.markdown("---")
    
    # Pain modifiers - What makes it worse (NEW)
    pain_worse_with = st.multiselect(
        "**What makes the pain worse?** (Select all that apply)",
        options=Config.PAIN_WORSE_WITH,
        default=get_form_data("pain_worse_with", []),
        key="pain_worse_select"
    )
    update_form_data("pain_worse_with", pain_worse_with)
    
    # Other - worse with
    if "Other" in pain_worse_with:
        other_worse = st.text_input(
            "Please specify what makes it worse:",
            value=get_form_data("other_pain_worse", ""),
            key="other_pain_worse_text"
        )
        update_form_data("other_pain_worse", other_worse)
    
    # Pain modifiers - What makes it better (NEW)
    pain_better_with = st.multiselect(
        "**What makes the pain feel better?** (Select all that apply)",
        options=Config.PAIN_BETTER_WITH,
        default=get_form_data("pain_better_with", []),
        key="pain_better_select"
    )
    update_form_data("pain_better_with", pain_better_with)
    
    # Other - better with
    if "Other" in pain_better_with:
        other_better = st.text_input(
            "Please specify what makes it better:",
            value=get_form_data("other_pain_better", ""),
            key="other_pain_better_text"
        )
        update_form_data("other_pain_better", other_better)
    
    # Pain progression (NEW)
    pain_progression = st.radio(
        "**Has the pain been changing over time?** *",
        options=Config.PAIN_PROGRESSION,
        index=Config.PAIN_PROGRESSION.index(get_form_data("pain_progression")) if get_form_data("pain_progression") else 0,
        key="pain_progression_radio"
    )
    update_form_data("pain_progression", pain_progression)

# =============================================================================
# SCREEN 4: MOVEMENT & ACTIVITY CONTEXT (ENHANCED WITH ADAPTIVE TRIGGERS)
# =============================================================================
elif current_step == 4:
    st.markdown('<div class="step-title">🏋️ Activity & Movement Context</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">What activities trigger or worsen your pain?</div>', unsafe_allow_html=True)
    
    # Activity that caused pain
    activity_context = st.selectbox(
        "**What activity caused or worsens the pain?** *",
        options=Config.ACTIVITY_CONTEXT,
        index=Config.ACTIVITY_CONTEXT.index(get_form_data("activity_context")) if get_form_data("activity_context") else 0,
        key="activity_context_select"
    )
    update_form_data("activity_context", activity_context)
    
    # Other activity
    if activity_context == "Other":
        other_activity = st.text_input(
            "Please specify the activity:",
            value=get_form_data("other_activity", ""),
            key="other_activity_text"
        )
        update_form_data("other_activity", other_activity)
    
    # Detailed description
    activity_description = st.text_area(
        "**Describe the specific movement or situation:**",
        value=get_form_data("activity_description", ""),
        placeholder="e.g., 'During heavy squats, when I'm at the bottom position' or 'When reaching overhead during overhead press'",
        height=100,
        help="Be as specific as possible - this helps us give better advice",
        key="activity_description_text"
    )
    update_form_data("activity_description", activity_description)

# =============================================================================
# SCREEN 5: RELIEF & IMPACT
# =============================================================================
elif current_step == 5:
    st.markdown('<div class="step-title">💊 Relief & Impact</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">What have you tried and how has it affected you?</div>', unsafe_allow_html=True)
    
    # Relief methods tried
    relief_methods = st.multiselect(
        "**What have you tried to relieve the pain?** (Select all that apply)",
        options=Config.RELIEF_METHODS + ["Other"],
        default=get_form_data("relief_methods", []),
        key="relief_methods_select"
    )
    update_form_data("relief_methods", relief_methods)
    
    # Other relief method
    if "Other" in relief_methods:
        other_relief = st.text_input(
            "Please specify other methods tried:",
            value=get_form_data("other_relief", ""),
            key="other_relief_text"
        )
        update_form_data("other_relief", other_relief)
    
    # Effectiveness (if methods tried)
    if relief_methods:
        relief_effectiveness = st.radio(
            "**How effective were these methods?**",
            ["Very effective", "Somewhat effective", "Not effective", "Made it worse"],
            index=["Very effective", "Somewhat effective", "Not effective", "Made it worse"].index(get_form_data("relief_effectiveness")) if get_form_data("relief_effectiveness") in ["Very effective", "Somewhat effective", "Not effective", "Made it worse"] else 0,
            key="relief_effectiveness_radio"
        )
        update_form_data("relief_effectiveness", relief_effectiveness)
    
    # DOMS differentiation
    st.markdown("---")
    pain_localization = st.radio(
        "**Is the pain localized to a specific area or spread across a muscle group?**",
        ["Localized (pinpoint or specific spot)", "Generalized (across a muscle group)"],
        index=["Localized (pinpoint or specific spot)", "Generalized (across a muscle group)"].index(get_form_data("pain_localization")) if get_form_data("pain_localization") else 0,
        key="pain_localization_radio"
    )
    update_form_data("pain_localization", pain_localization)
    
    # DOMS improvement question (if generalized)
    if "Generalized" in pain_localization:
        doms_improvement = st.radio(
            "**Does the discomfort improve as you move or warm up?**",
            ["Yes, it gets better with movement", "No, it stays the same or worsens"],
            index=["Yes, it gets better with movement", "No, it stays the same or worsens"].index(get_form_data("doms_improvement")) if get_form_data("doms_improvement") else 0,
            key="doms_improvement_radio"
        )
        update_form_data("doms_improvement", doms_improvement)
    else:
        update_form_data("doms_improvement", "Not applicable")
    
    # Functional impact
    st.markdown("---")
    functional_impact = st.radio(
        "**How is the pain affecting your daily activities or workouts?** *",
        ["Minimal limitation (can train with some modification)", "Moderate limitation (significant impact on performance)", "Severe limitation (unable to perform most activities)"],
        index=["Minimal limitation (can train with some modification)", "Moderate limitation (significant impact on performance)", "Severe limitation (unable to perform most activities)"].index(get_form_data("functional_impact")) if get_form_data("functional_impact") else 0,
        key="functional_impact_radio"
    )
    update_form_data("functional_impact", functional_impact)

# =============================================================================
# SCREEN 6: RED FLAGS & HISTORY
# =============================================================================
elif current_step == 6:
    st.markdown('<div class="step-title">🚨 Safety Check & History</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-description">Help us identify if you need immediate medical attention</div>', unsafe_allow_html=True)
    
    # Red flag symptoms
    st.warning("⚠️ Select any symptoms you're experiencing. These may indicate a need for professional evaluation.")
    
    red_flags = st.multiselect(
        "**Are you experiencing any of these symptoms?**",
        options=Config.RED_FLAG_SYMPTOMS,
        default=get_form_data("red_flags", []),
        key="red_flags_select"
    )
    update_form_data("red_flags", red_flags)
    
    # Other red flags
    other_red_flags = st.text_input(
        "**Any other unusual symptoms?**",
        value=get_form_data("other_red_flags", ""),
        placeholder="e.g., numbness, tingling, weakness...",
        key="other_red_flags_text"
    )
    update_form_data("other_red_flags", other_red_flags)
    
    st.markdown("---")
    
    # Previous injuries
    previous_injuries = st.radio(
        "**Have you had similar issues with this area before?** *",
        ["Yes", "No, first time with this issue"],
        index=["Yes", "No, first time with this issue"].index(get_form_data("previous_injuries")) if get_form_data("previous_injuries") else 0,
        key="previous_injuries_radio"
    )
    update_form_data("previous_injuries", previous_injuries)
    
    # Injury details
    if previous_injuries == "Yes":
        injury_details = st.text_area(
            "Please describe your previous injuries:",
            value=get_form_data("injury_details", ""),
            height=100,
            placeholder="e.g., 'Sprained the same ankle 6 months ago during basketball'",
            key="injury_details_text"
        )
        update_form_data("injury_details", injury_details)
    
    # Additional notes
    st.markdown("---")
    additional_notes = st.text_area(
        "**Any additional information you'd like to share?**",
        value=get_form_data("additional_notes", ""),
        height=100,
        placeholder="Any additional context about your pain, training, or medical history that might be relevant...",
        key="additional_notes_text"
    )
    update_form_data("additional_notes", additional_notes)

# =============================================================================
# NAVIGATION BUTTONS
# =============================================================================
st.markdown("---")
col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    if current_step > 1:
        if st.button("⬅️ Back", use_container_width=True):
            set_current_step(current_step - 1)
            st.rerun()

with col2:
    # Clear assessment button
    if st.button("🔄 Start Over", use_container_width=True, type="secondary"):
        clear_form_data()
        set_current_step(1)
        st.rerun()

with col3:
    if current_step < total_steps:
        # Validate before allowing next
        if st.button("Next ➡️", use_container_width=True, type="primary"):
            is_valid, missing = validate_step_data(current_step)
            if is_valid:
                set_current_step(current_step + 1)
                st.rerun()
            else:
                st.error(f"Please complete required fields: {', '.join(missing)}")
    else:
        # Final step - submit
        if st.button("Get Recovery Advice 🎯", use_container_width=True, type="primary"):
            is_valid, missing = validate_step_data(current_step)
            if is_valid:
                # Navigate to results page
                st.switch_page("pages/3_✅_Results.py")
            else:
                st.error(f"Please complete required fields: {', '.join(missing)}")

# Help section
st.markdown("---")
with st.expander("💡 Tips for Better Recommendations"):
    st.markdown("""
    **To get the most accurate recovery advice:**
    
    1. **Be specific** - The more detail you provide about movements and timing, the better
    2. **Be honest** - Accurate pain levels help us give appropriate recommendations
    3. **Include context** - Mention recent training changes, fatigue levels, etc.
    4. **Red flags matter** - Don't ignore warning symptoms - they're there for your safety
    5. **Previous injuries** - Past issues can inform current recovery strategies
    
    **Privacy Note:** Your data is only used to generate recovery recommendations and is not stored permanently.
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray; font-size: 0.9em;'>"
    "Recovery Aid Finder | Evidence-Based Recovery Recommendations<br>"
    "Not a substitute for professional medical advice"
    "</div>",
    unsafe_allow_html=True
)

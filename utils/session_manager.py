"""
Session state management utilities for Streamlit.
Handles user session persistence across pages and tracks assessment progress.
"""

import streamlit as st
import uuid
from typing import Any, Optional
from models.user_input import AssessmentSession, DEFAULT_FORM_DATA


def initialize_session_state():
    """Initialize session state with default values."""
    
    # Generate unique session ID if not exists
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())
    
    # Initialize assessment tracking
    if "assessment_count" not in st.session_state:
        st.session_state.assessment_count = 0
    
    if "has_paid" not in st.session_state:
        st.session_state.has_paid = False
    
    # Initialize current step tracking
    if "current_step" not in st.session_state:
        st.session_state.current_step = 1
    
    # Initialize form data with defaults
    if "form_data" not in st.session_state:
        st.session_state.form_data = DEFAULT_FORM_DATA.copy()
    
    # Initialize AI response storage
    if "recovery_advice" not in st.session_state:
        st.session_state.recovery_advice = None
    
    # Initialize assessment completion flag
    if "assessment_completed" not in st.session_state:
        st.session_state.assessment_completed = False
    
    # Initialize response cache
    if "response_cache" not in st.session_state:
        st.session_state.response_cache = {}


def get_session_data(key: str, default: Any = None) -> Any:
    """Safely get data from session state."""
    return st.session_state.get(key, default)


def set_session_data(key: str, value: Any):
    """Set data in session state."""
    st.session_state[key] = value


def update_form_data(field: str, value: Any):
    """Update a specific field in form data."""
    if "form_data" not in st.session_state:
        st.session_state.form_data = DEFAULT_FORM_DATA.copy()
    st.session_state.form_data[field] = value


def get_form_data(field: str, default: Any = None) -> Any:
    """Get a specific field from form data."""
    if "form_data" not in st.session_state:
        return default
    return st.session_state.form_data.get(field, default)


def clear_form_data():
    """Clear all form data and reset to defaults."""
    st.session_state.form_data = DEFAULT_FORM_DATA.copy()
    st.session_state.current_step = 1
    st.session_state.assessment_completed = False
    st.session_state.recovery_advice = None


def increment_assessment_count():
    """Increment the assessment count."""
    st.session_state.assessment_count += 1


def can_access_results(free_limit: int = 1) -> bool:
    """Check if user can access results based on assessment count and payment status."""
    return st.session_state.has_paid or st.session_state.assessment_count < free_limit


def mark_assessment_complete():
    """Mark current assessment as completed."""
    st.session_state.assessment_completed = True
    increment_assessment_count()


def is_assessment_completed() -> bool:
    """Check if assessment is completed."""
    return st.session_state.get("assessment_completed", False)


def get_current_step() -> int:
    """Get current questionnaire step."""
    return st.session_state.get("current_step", 1)


def set_current_step(step: int):
    """Set current questionnaire step."""
    st.session_state.current_step = step


def next_step():
    """Move to next questionnaire step."""
    current = get_current_step()
    set_current_step(current + 1)


def previous_step():
    """Move to previous questionnaire step."""
    current = get_current_step()
    if current > 1:
        set_current_step(current - 1)


def get_progress_percentage(total_steps: int = 5) -> float:
    """Calculate progress percentage based on current step."""
    current = get_current_step()
    return min((current / total_steps) * 100, 100.0)


def validate_step_data(step: int) -> tuple[bool, str]:
    """
    Validate that required data for a step is filled.
    Returns (is_valid, error_message).
    """
    form_data = st.session_state.get("form_data", {})
    
    if step == 1:
        # Screen 1: Body part, pain type
        if not form_data.get("body_part"):
            return False, "Please select a body part."
        if not form_data.get("pain_types") or len(form_data.get("pain_types", [])) == 0:
            return False, "Please select at least one pain type."
    
    elif step == 2:
        # Screen 2: Severity, timing
        if not form_data.get("pain_duration"):
            return False, "Please specify when the pain started."
        if not form_data.get("pain_occurrence") or len(form_data.get("pain_occurrence", [])) == 0:
            return False, "Please select when the pain occurs."
    
    elif step == 3:
        # Screen 3: Activity context
        if not form_data.get("activity_context"):
            return False, "Please select the activity that caused the discomfort."
    
    elif step == 4:
        # Screen 4: Relief and impact
        if not form_data.get("pain_localization"):
            return False, "Please specify if the pain is localized or generalized."
        if not form_data.get("functional_impact"):
            return False, "Please select how the pain affects your activities."
    
    elif step == 5:
        # Screen 5: Red flags and history
        if not form_data.get("previous_injuries"):
            return False, "Please indicate if you've had similar injuries before."
    
    return True, ""


def cache_ai_response(input_hash: str, response: str):
    """Cache AI response for identical inputs."""
    if "response_cache" not in st.session_state:
        st.session_state.response_cache = {}
    st.session_state.response_cache[input_hash] = response


def get_cached_response(input_hash: str) -> Optional[str]:
    """Get cached AI response if available."""
    return st.session_state.get("response_cache", {}).get(input_hash)


def get_session_summary() -> dict:
    """Get summary of current session for debugging/analytics."""
    return {
        "session_id": st.session_state.get("session_id"),
        "assessment_count": st.session_state.get("assessment_count", 0),
        "current_step": st.session_state.get("current_step", 1),
        "has_paid": st.session_state.get("has_paid", False),
        "assessment_completed": st.session_state.get("assessment_completed", False),
    }

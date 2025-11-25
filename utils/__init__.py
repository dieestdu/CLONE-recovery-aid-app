# This file makes the utils directory a Python package
from .session_manager import (
    initialize_session_state,
    get_session_data,
    set_session_data,
    update_form_data,
    get_form_data,
    clear_form_data,
    can_access_results,
    mark_assessment_complete,
    is_assessment_completed,
    get_current_step,
    set_current_step,
    next_step,
    previous_step,
    get_progress_percentage,
    validate_step_data
)

from .validators import (
    validate_required_field,
    validate_pain_severity,
    sanitize_text_input,
    detect_red_flags_in_text,
    check_for_emergency_symptoms,
    validate_complete_assessment
)

from .ai_handler import (
    get_recovery_advice,
    get_fallback_advice
)

__all__ = [
    # Session manager
    "initialize_session_state",
    "get_session_data",
    "set_session_data",
    "update_form_data",
    "get_form_data",
    "clear_form_data",
    "can_access_results",
    "mark_assessment_complete",
    "is_assessment_completed",
    "get_current_step",
    "set_current_step",
    "next_step",
    "previous_step",
    "get_progress_percentage",
    "validate_step_data",
    # Validators
    "validate_required_field",
    "validate_pain_severity",
    "sanitize_text_input",
    "detect_red_flags_in_text",
    "check_for_emergency_symptoms",
    "validate_complete_assessment",
    # AI handler
    "get_recovery_advice",
    "get_fallback_advice"
]

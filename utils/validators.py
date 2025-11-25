"""
Input validation utilities for user data.
Ensures data quality and detects potential red flags.
"""

import re
from typing import List, Tuple


def validate_required_field(value: any, field_name: str) -> Tuple[bool, str]:
    """
    Validate that a required field is not empty.
    Returns (is_valid, error_message).
    """
    if value is None or value == "" or (isinstance(value, list) and len(value) == 0):
        return False, f"{field_name} is required."
    return True, ""


def validate_pain_severity(severity: int) -> Tuple[bool, str]:
    """Validate pain severity is within 1-10 range."""
    if not isinstance(severity, int):
        return False, "Pain severity must be a number."
    if severity < 1 or severity > 10:
        return False, "Pain severity must be between 1 and 10."
    return True, ""


def sanitize_text_input(text: str, max_length: int = 1000) -> str:
    """
    Sanitize user text input.
    Removes potentially harmful content and limits length.
    """
    if not text:
        return ""
    
    # Remove leading/trailing whitespace
    text = text.strip()
    
    # Limit length
    if len(text) > max_length:
        text = text[:max_length]
    
    # Remove potential script tags (basic XSS prevention)
    text = re.sub(r'<script[^>]*>.*?</script>', '', text, flags=re.IGNORECASE | re.DOTALL)
    
    return text


def detect_red_flags_in_text(text: str) -> List[str]:
    """
    Detect potential red flag keywords in free-text input.
    Returns list of detected red flags.
    """
    if not text:
        return []
    
    text_lower = text.lower()
    detected_flags = []
    
    # Red flag keywords
    red_flag_keywords = {
        "severe_pain": ["unbearable", "excruciating", "worst pain", "10/10"],
        "trauma": ["accident", "fall", "crash", "hit by", "collision"],
        "fever": ["fever", "chills", "hot", "temperature"],
        "numbness": ["numb", "can't feel", "no sensation", "tingling all over"],
        "swelling": ["swollen", "ballooned", "huge swelling"],
        "breathing": ["can't breathe", "difficulty breathing", "shortness of breath"],
        "chest_pain": ["chest pain", "heart", "cardiac"],
        "sudden": ["sudden", "instantly", "all at once", "immediate"],
    }
    
    for flag_type, keywords in red_flag_keywords.items():
        for keyword in keywords:
            if keyword in text_lower:
                detected_flags.append(flag_type)
                break
    
    return list(set(detected_flags))  # Remove duplicates


def validate_email(email: str) -> Tuple[bool, str]:
    """Validate email format (for future payment/contact features)."""
    if not email:
        return False, "Email is required."
    
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, email):
        return False, "Please enter a valid email address."
    
    return True, ""


def check_for_emergency_symptoms(form_data: dict) -> Tuple[bool, List[str]]:
    """
    Check if user has emergency symptoms requiring immediate medical attention.
    Returns (is_emergency, list_of_urgent_symptoms).
    """
    urgent_symptoms = []
    
    # Check pain severity
    if form_data.get("pain_severity", 0) >= 9:
        urgent_symptoms.append("Severe pain level (9-10/10)")
    
    # Check red flags
    red_flags = form_data.get("red_flags", [])
    emergency_flags = [
        "Sudden, severe swelling",
        "Inability to bear weight",
        "Persistent numbness or tingling",
        "Fever or chills associated with the pain",
        "Recent trauma or injury to the area"
    ]
    
    for flag in red_flags:
        if flag in emergency_flags:
            urgent_symptoms.append(flag)
    
    # Check free text for red flags
    additional_notes = form_data.get("additional_notes", "")
    text_flags = detect_red_flags_in_text(additional_notes)
    
    if "fever" in text_flags or "breathing" in text_flags or "chest_pain" in text_flags:
        urgent_symptoms.append("Emergency keywords detected in description")
    
    is_emergency = len(urgent_symptoms) > 0
    return is_emergency, urgent_symptoms


def validate_complete_assessment(form_data: dict) -> Tuple[bool, List[str]]:
    """
    Validate that all required fields for a complete assessment are filled.
    Returns (is_valid, list_of_missing_fields).
    """
    required_fields = {
        "body_part": "Body part",
        "pain_types": "Pain type(s)",
        "pain_duration": "Pain onset timing",
        "pain_occurrence": "When pain occurs",
        "activity_context": "Activity context",
        "pain_localization": "Pain localization",
        "functional_impact": "Functional impact",
        "previous_injuries": "Previous injury history"
    }
    
    missing_fields = []
    
    for field, label in required_fields.items():
        value = form_data.get(field)
        if value is None or value == "" or (isinstance(value, list) and len(value) == 0):
            missing_fields.append(label)
    
    is_valid = len(missing_fields) == 0
    return is_valid, missing_fields

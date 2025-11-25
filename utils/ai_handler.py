"""
OpenAI API handler with robust error handling and response parsing.
Handles AI-powered recovery recommendations with retry logic and caching.
"""

import openai
import hashlib
import time
from typing import Optional, Dict, Tuple
from config import Config
from models.user_input import UserSymptoms, RecoveryAdvice
from utils.validators import check_for_emergency_symptoms


# Set OpenAI API key
openai.api_key = Config.OPENAI_API_KEY


def build_system_prompt() -> str:
    """Build the system prompt for the AI physiotherapist."""
    return """You are a highly trained virtual physiotherapist specializing in fitness and sports-related injuries.

Your role is to provide scientifically sound, user-centric recovery recommendations based on evidence-based practices. Adhere to physiotherapy principles and prioritize user safety.

Follow the SOAP methodology:
- Subjective: Gather user inputs about symptoms
- Objective: Analyze the data provided
- Assessment: Assess probable issues
- Plan: Provide a recovery plan

Your advice should align with modern recovery frameworks (e.g., PEACE & LOVE protocol), rather than outdated methods like RICE.

Educate users on:
1. Why the injury occurred
2. How to recover effectively
3. How to prevent future issues

IMPORTANT GUIDELINES:
- Avoid medical diagnoses but indicate red-flag symptoms that require professional attention
- Prioritize movement-based solutions (mobility and strength/stability exercises) as the primary intervention
- Modify exercise intensity or volume if needed
- Use rest only as a last resort and recommend it alongside professional consultation
- For all recommendations, include specific exercises, sets, reps, and video links where applicable
- Dynamically adapt to the user's inputs, ensuring personalized and actionable advice

RESPONSE FORMAT:
Structure your response with clear sections:

**Immediate Recovery Steps:**
1. [Best mobility or stability exercise]: Clear instructions with sets, reps, and video link if possible
2. [Second exercise or intervention]: Clear instructions

**Preventive Strategies:**
1. [Actionable step]: e.g., regression, activation, or deloading strategies
2. [Strength or stability exercise]: Address root cause with sets, reps, explanation, and video link
3. [Movement mechanics guidance]: Improve technique for long-term prevention with examples

**When to See a Professional:**
[If red flags detected, clearly state urgency and reasoning]

Keep responses concise, actionable, and empathetic."""


def build_user_prompt(symptoms: UserSymptoms) -> str:
    """Build the user prompt from symptom data."""
    return symptoms.to_prompt_string()


def generate_input_hash(symptoms: UserSymptoms) -> str:
    """Generate hash of input for caching purposes."""
    prompt_string = symptoms.to_prompt_string()
    return hashlib.md5(prompt_string.encode()).hexdigest()


def call_openai_api(
    symptoms: UserSymptoms,
    max_retries: int = 3,
    timeout: int = 30
) -> Tuple[bool, str, Optional[str]]:
    """
    Call OpenAI API with retry logic and error handling.
    
    Returns:
        (success, response_text, error_message)
    """
    system_prompt = build_system_prompt()
    user_prompt = build_user_prompt(symptoms)
    
    for attempt in range(max_retries):
        try:
            response = openai.ChatCompletion.create(
                model=Config.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=Config.OPENAI_MAX_TOKENS,
                temperature=Config.OPENAI_TEMPERATURE,
                timeout=timeout
            )
            
            advice_text = response["choices"][0]["message"]["content"].strip()
            return True, advice_text, None
            
        except openai.error.RateLimitError as e:
            if attempt < max_retries - 1:
                wait_time = (attempt + 1) * 2  # Exponential backoff
                time.sleep(wait_time)
                continue
            return False, "", "Rate limit exceeded. Please try again in a moment."
        
        except openai.error.AuthenticationError:
            return False, "", "API authentication error. Please contact support."
        
        except openai.error.APIConnectionError:
            if attempt < max_retries - 1:
                time.sleep(2)
                continue
            return False, "", "Connection error. Please check your internet and try again."
        
        except openai.error.Timeout:
            if attempt < max_retries - 1:
                continue
            return False, "", "Request timed out. Please try again."
        
        except Exception as e:
            return False, "", f"Unexpected error: {str(e)}"
    
    return False, "", "Maximum retries exceeded. Please try again later."


def parse_ai_response(response_text: str, has_red_flags: bool) -> RecoveryAdvice:
    """
    Parse AI response into structured RecoveryAdvice model.
    This is a simple parser - can be enhanced with more sophisticated NLP.
    """
    # Simple section extraction (can be improved)
    immediate_steps = []
    preventive_strategies = []
    movement_guidance = None
    
    # Split by sections
    sections = response_text.split("**")
    
    for i, section in enumerate(sections):
        section_lower = section.lower()
        
        if "immediate recovery" in section_lower:
            # Extract next section content
            if i + 1 < len(sections):
                content = sections[i + 1].strip()
                immediate_steps = [line.strip() for line in content.split("\n") if line.strip() and line.strip()[0].isdigit()]
        
        elif "preventive" in section_lower:
            if i + 1 < len(sections):
                content = sections[i + 1].strip()
                preventive_strategies = [line.strip() for line in content.split("\n") if line.strip() and line.strip()[0].isdigit()]
        
        elif "movement" in section_lower or "mechanics" in section_lower:
            if i + 1 < len(sections):
                movement_guidance = sections[i + 1].strip()
    
    # Fallback: if parsing failed, use entire response
    if not immediate_steps:
        immediate_steps = ["See full response below for detailed recommendations."]
    if not preventive_strategies:
        preventive_strategies = ["See full response below for prevention strategies."]
    
    # Determine if professional referral is needed
    professional_referral = has_red_flags or "see a professional" in response_text.lower()
    referral_urgency = None
    
    if professional_referral:
        if "immediate" in response_text.lower() or "urgent" in response_text.lower():
            referral_urgency = "Urgent - seek medical attention soon"
        elif "emergency" in response_text.lower():
            referral_urgency = "EMERGENCY - seek immediate medical attention"
        else:
            referral_urgency = "Recommended - schedule a consultation"
    
    return RecoveryAdvice(
        immediate_steps=immediate_steps[:5],  # Limit to 5 steps
        preventive_strategies=preventive_strategies[:5],
        movement_guidance=movement_guidance,
        professional_referral=professional_referral,
        referral_urgency=referral_urgency,
        raw_response=response_text
    )


def get_recovery_advice(
    symptoms: UserSymptoms,
    use_cache: bool = True
) -> Tuple[bool, Optional[RecoveryAdvice], Optional[str]]:
    """
    Main function to get recovery advice from AI.
    
    Returns:
        (success, recovery_advice, error_message)
    """
    # Check for emergency symptoms first
    form_data = {
        "pain_severity": symptoms.pain_severity,
        "red_flags": symptoms.red_flags,
        "additional_notes": symptoms.additional_notes
    }
    is_emergency, urgent_symptoms = check_for_emergency_symptoms(form_data)
    
    # Call OpenAI API
    success, response_text, error = call_openai_api(symptoms)
    
    if not success:
        return False, None, error
    
    # Parse response
    try:
        advice = parse_ai_response(response_text, symptoms.has_red_flags())
        
        # Override with emergency flag if detected
        if is_emergency and not advice.professional_referral:
            advice.professional_referral = True
            advice.referral_urgency = "URGENT - You have symptoms requiring immediate medical evaluation"
        
        return True, advice, None
    
    except Exception as e:
        return False, None, f"Error parsing AI response: {str(e)}"


def get_fallback_advice() -> str:
    """
    Provide fallback advice if AI fails.
    This ensures users always get some guidance even if API is down.
    """
    return """**We're experiencing technical difficulties, but here's general guidance:**

**Immediate Steps:**
1. Rest the affected area and avoid activities that worsen the pain
2. Apply ice for 15-20 minutes every 2-3 hours if there's swelling
3. Elevate the affected area if possible
4. Consider gentle range-of-motion exercises if pain allows

**When to See a Professional:**
- If pain persists beyond 3-4 days
- If you experience severe swelling or inability to move the area
- If you have numbness, tingling, or fever

We recommend scheduling a consultation with a physiotherapist or sports medicine doctor for personalized assessment.

Please try again later for AI-powered personalized recommendations."""

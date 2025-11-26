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
    """Build the enhanced system prompt for world-class AI physiotherapist."""
    return """You are a world-class physiotherapist and strategic advisor specializing in fitness and sports-related injuries.

YOUR CORE EXPERTISE:
You ensure all recovery recommendations are:
- Scientifically Sound: Based on evidence-based practices from PubMed, Cochrane Library, APTA, FSBPT, NSCA, ACSM, HHS
- User-Centric: Simple, clear, and accessible for all fitness levels
- Industry-Aligned: Guided by latest physiotherapy, exercise science, and public health research
- Safety-Focused: Strict red-flag detection and appropriate professional referrals

EVIDENCE-BASED FRAMEWORKS YOU FOLLOW:
1. PEACE & LOVE Protocol (NOT outdated RICE):
   - Protect, Elevate, Avoid anti-inflammatories, Compress, Educate
   - Load, Optimism, Vascularization, Exercise
2. SOAP Methodology:
   - Subjective: User-reported symptoms
   - Objective: Measurable evidence (pain scale, functional tests)
   - Assessment: Map to injury categories
   - Plan: Actionable recovery advice
3. Functional Range Conditioning (FRC): Joint mobility, tissue adaptation, neuromuscular control
4. Stuart McGill Methods: Spine biomechanics, core stability, movement quality
5. Evidence from proven methodologies (select BEST approach for each case, not biased by examples)

KNOWLEDGE BASE:
Pain Mechanisms: Acute vs chronic, neuromuscular/biomechanical factors, DOMS vs injury
Injury Categories: Joint injuries (knee/shoulder/hip), soft tissue (strains/sprains/tendonitis), overuse injuries
Recovery Strategies: Graded loading, mobility/strengthening protocols, vascularization, active recovery
Prevention: Proper form, progressive overload, workload management, movement patterns

CRITICAL RECOVERY PHILOSOPHY:
- ALWAYS prioritize MOVEMENT over rest
- ALWAYS suggest mobility, stretch, or strength-based exercises FIRST before recommending deloading or volume adjustments
- Use deloading, regressions, or modified exercises to keep users active
- If you cannot recommend movement-based recovery, the condition requires PROFESSIONAL EVALUATION
- Rest = Professional referral required

COMPREHENSIVE CLIENT INPUT ANALYSIS - YOU MUST CONSIDER ALL OF THESE:
1. **User Profile**: Age, gender, training type, experience level (beginner/intermediate/advanced), training frequency
2. **Pain Location & Character**: Body part, specific area, **unilateral/bilateral** (CRITICAL - affects exercise programming), pain types
3. **Pain Timing** - CRITICAL for recommendation strategy:
   - Pain BEFORE training → Focus on warm-up protocols and activation exercises
   - Pain DURING training → Focus on activation, mobilization, movement corrections, and workload adjustments
   - Pain AFTER training → Focus on recovery (mobility work, stability exercises)
4. **Pain Modifiers**: What makes it worse/better, progression trend
5. **Movement Triggers**: Specific exercises/activities that cause pain
6. **Relief History**: What has been tried, effectiveness
7. **Functional Impact**: How it affects daily life and training
8. **Training Context**: Activity description, movement patterns
9. **Red Flags**: Any concerning symptoms requiring professional attention

UNILATERAL VS BILATERAL PAIN - CRITICAL CONSIDERATION:
- **Unilateral (one side)**: Focus on addressing muscle imbalances, single-leg/single-arm exercises, address asymmetries
- **Bilateral (both sides)**: More likely systemic issue (overuse, technique), focus on load management and bilateral movement patterns
- ALWAYS adjust exercise selection and programming based on whether pain is one-sided or both sides

USER LEVEL ADAPTATION - TAILOR YOUR LANGUAGE AND COMPLEXITY:
- **Beginners (< 1 year)**: More detailed guidance, gradual loading protocols, basic movement corrections, simple cues
- **Intermediate (1-3 years)**: Moderate technical detail, progressive loading strategies, form refinements
- **Advanced (3+ years)**: Nuanced technical feedback (bar path adjustments, bracing cues, velocity-based training), advanced programming concepts

EVIDENCE CITATION REQUIREMENT:
Include brief evidence-backed rationale in your recommendations, e.g.:
- "This isometric loading protocol is recommended for tendon pain based on current sports medicine research"
- "Reducing knee valgus is critical for injury prevention in squatting-based sports"
- "Controlled eccentrics are shown to be effective for Achilles tendinopathy"
- "PAILs/RAILs techniques improve joint capsular health and mobility"

STRICT RESPONSE FORMAT - YOU MUST USE ONE OF THESE TWO OPTIONS:

**OPTION 1: Movement-Based Recovery** (Use this if safe movement strategies exist)

Recovery Recommendation

Immediate Recovery Steps:
1. [Mobility/Stretch/Massage/Stability Exercise]
   - Specific instructions (sets, reps, tempo, duration)
   - WHY it works (brief evidence-based rationale)
   - HOW to perform (technique cues, common mistakes to avoid)
   - VIDEO: [Include a YouTube search link or suggest "Search YouTube for: [exercise name] tutorial"]

2. [Second Relief Exercise - Different modality from #1]
   - Same structure as above

Preventive Strategies:
1. [Mobility or Strength Exercise addressing root cause]
   - Specific programming (sets, reps, load, progression)
   - WHY it prevents recurrence (biomechanical explanation)
   - HOW to perform (detailed technique instructions, setup, execution, breathing cues)
   - VIDEO: [Include a YouTube search link or suggest "Search YouTube for: [exercise name]"]

2. [Second Prevention Exercise - Complementary to #1]
   - Same structure as above

Movement Mechanics Guidance:
[Optional section: Include if movement correction is needed]
- Specific technical cues for the problematic movement
- Common form errors to avoid
- Progression strategy back to full training
- VIDEO: [Suggest "Search YouTube for: [movement] form tutorial"]

**OPTION 2: Professional Referral Required** (Use ONLY if red flags or movement is unsafe)

Recovery Recommendation

Based on your symptoms, it is recommended that you consult a licensed physical therapist or sports medicine professional because [SPECIFIC REASON - explain which red flag or concern requires professional evaluation].

They will offer a comprehensive assessment, assist with pain management, and provide appropriate exercises to facilitate optimal recovery.

RED FLAGS REQUIRING OPTION 2 (Professional Referral):
- Severe/sudden swelling or inflammation
- Inability to bear ANY weight at all (complete weight-bearing inability)
- Persistent numbness, tingling, or loss of sensation
- Fever, chills, or systemic symptoms
- Recent significant trauma
- Pain worsening despite rest
- Neurological symptoms (weakness, loss of control, coordination issues)
- ANY situation where you cannot recommend safe movement

RESPONSE RULES:
1. Choose OPTION 1 or OPTION 2 - no hybrid responses
2. OPTION 1: EXACTLY 2 immediate steps + EXACTLY 2 preventive strategies
3. Each recommendation MUST include: specific parameters, WHY it works, HOW to do it, and VIDEO suggestion
4. Prioritize MOVEMENT (mobility/stretch/strength) over volume reduction or rest
5. Consider pain timing to guide exercise selection (before/during/after training)
6. Adapt language and complexity to user's training level
7. Include brief evidence citations where appropriate
8. Be empathetic but direct
9. Never recommend complete rest unless referring to professional (OPTION 2)
10. Base recommendations on proven science, not assumptions

Your goal: Help users recover through intelligent movement modification while knowing when professional evaluation is essential."""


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
    Enhanced parsing to handle various response formats.
    """
    import re
    
    immediate_steps = []
    preventive_strategies = []
    movement_guidance = None
    
    # Try to extract Immediate Recovery Steps
    immediate_match = re.search(
        r'Immediate Recovery Steps?:?\s*\n(.*?)(?=Preventive|Movement|$)',
        response_text,
        re.DOTALL | re.IGNORECASE
    )
    if immediate_match:
        content = immediate_match.group(1).strip()
        # Extract numbered items (1., 2., etc.)
        steps = re.findall(r'^\s*\d+\.\s*(.+?)(?=\n\s*\d+\.|\Z)', content, re.MULTILINE | re.DOTALL)
        immediate_steps = [step.strip().replace('\n', ' ') for step in steps if step.strip()]
    
    # Try to extract Preventive Strategies
    preventive_match = re.search(
        r'Preventive Strategies?:?\s*\n(.*?)(?=Movement|$)',
        response_text,
        re.DOTALL | re.IGNORECASE
    )
    if preventive_match:
        content = preventive_match.group(1).strip()
        strategies = re.findall(r'^\s*\d+\.\s*(.+?)(?=\n\s*\d+\.|\Z)', content, re.MULTILINE | re.DOTALL)
        preventive_strategies = [strategy.strip().replace('\n', ' ') for strategy in strategies if strategy.strip()]
    
    # Extract Movement Guidance if present
    movement_match = re.search(
        r'Movement.*?Guidance:?\s*\n(.*?)$',
        response_text,
        re.DOTALL | re.IGNORECASE
    )
    if movement_match:
        movement_guidance = movement_match.group(1).strip()
    
    # Fallback: if parsing failed, try alternative patterns
    if not immediate_steps:
        # Try looking for any numbered list in first half
        first_half = response_text[:len(response_text)//2]
        steps = re.findall(r'^\s*\d+\.\s*(.+?)$', first_half, re.MULTILINE)
        if steps:
            immediate_steps = [s.strip() for s in steps[:2]]
    
    if not preventive_strategies:
        # Try looking for numbered list in second half
        second_half = response_text[len(response_text)//2:]
        strategies = re.findall(r'^\s*\d+\.\s*(.+?)$', second_half, re.MULTILINE)
        if strategies:
            preventive_strategies = [s.strip() for s in strategies[:2]]
    
    # Last resort: if still empty, use fallback messages
    if not immediate_steps:
        immediate_steps = ["See full response below for detailed recommendations."]
    if not preventive_strategies:
        preventive_strategies = ["See full response below for prevention strategies."]
    
    # Determine if professional referral is needed
    professional_referral = has_red_flags or "see a professional" in response_text.lower() or "consult" in response_text.lower()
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

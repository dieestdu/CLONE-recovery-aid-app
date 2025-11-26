"""
Data models for user input validation and type safety.
Uses Pydantic for data validation and structured data handling.
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, field_validator


class UserSymptoms(BaseModel):
    """Model for user symptom input data with comprehensive patient profiling."""
    
    # Screen 1: User Profile (Demographics & Training History)
    name: Optional[str] = Field(None, description="User's name for personalization")
    gender: str = Field(..., description="User's gender")
    age: int = Field(..., ge=13, le=120, description="User's age")
    primary_exercise: str = Field(..., description="Primary form of exercise/training")
    training_years: str = Field(..., description="Years of training experience")
    weekly_frequency: str = Field(..., description="Training frequency per week")
    
    # Screen 2: Body Part, Pain Location & Type
    body_part: str = Field(..., description="Primary body part affected")
    specific_part: Optional[str] = Field(None, description="Specific area within body part")
    pain_side: str = Field(..., description="Unilateral (left/right) or bilateral")
    pain_types: List[str] = Field(..., min_items=1, description="Types of pain experienced")
    clicking_with_pain: Optional[str] = Field(None, description="If clicking/popping, is it painful?")
    
    # Screen 3: Pain Details & Modifiers
    pain_severity: int = Field(..., ge=1, le=10, description="Pain severity on 1-10 scale")
    pain_occurrence: List[str] = Field(..., min_items=1, description="When pain occurs")
    pain_duration: str = Field(..., description="When pain started")
    other_pain_occurrence: Optional[str] = Field(None, description="Other pain occurrence details")
    pain_worse_with: List[str] = Field(default_factory=list, description="What makes pain worse")
    pain_better_with: List[str] = Field(default_factory=list, description="What makes pain better")
    pain_progression: str = Field(..., description="Pain trend: worsening/same/improving")
    
    # Screen 4: Movement & Activity Context
    activity_context: str = Field(..., description="Activity that caused/worsens pain")
    activity_description: Optional[str] = Field(None, description="Detailed movement description")
    movement_triggers: List[str] = Field(default_factory=list, description="Specific movements causing pain")
    
    # Screen 5: Relief and Impact
    relief_methods: List[str] = Field(default_factory=list, description="Methods tried for relief")
    relief_effectiveness: Optional[str] = Field(None, description="How effective relief methods are")
    pain_localization: str = Field(..., description="Localized or generalized pain")
    doms_improvement: Optional[str] = Field(None, description="Improvement with movement (DOMS check)")
    functional_impact: str = Field(..., description="Impact on daily activities/workouts")
    
    # Screen 6: Red Flags and History
    red_flags: List[str] = Field(default_factory=list, description="Red flag symptoms")
    other_red_flags: Optional[str] = Field(None, description="Other unusual symptoms")
    previous_injuries: str = Field(..., description="History of similar injuries")
    injury_details: Optional[str] = Field(None, description="Details of previous injuries")
    
    # Additional Context
    additional_notes: Optional[str] = Field(None, description="Any additional context")
    
    @field_validator('pain_severity')
    @classmethod
    def validate_pain_severity(cls, v):
        """Ensure pain severity is within valid range."""
        if not 1 <= v <= 10:
            raise ValueError('Pain severity must be between 1 and 10')
        return v

    @field_validator('age')
    @classmethod
    def validate_age(cls, v):
        """Ensure age is reasonable."""
        if not 13 <= v <= 120:
            raise ValueError('Age must be between 13 and 120')
        return v
    
    def has_red_flags(self) -> bool:
        """Check if user has any red flag symptoms."""
        if not self.red_flags:
            return False
        # "No" is not a red flag
        red_flag_symptoms = [rf for rf in self.red_flags if rf != "No"]
        return len(red_flag_symptoms) > 0
    
    def get_severity_level(self) -> str:
        """Get severity level based on pain score."""
        if self.pain_severity <= 3:
            return "Mild"
        elif self.pain_severity <= 6:
            return "Moderate"
        elif self.pain_severity <= 8:
            return "Severe"
        else:
            return "Critical"
    
    def get_training_level(self) -> str:
        """Get training experience level."""
        if self.training_years == "Less than 6 months":
            return "Beginner"
        elif self.training_years in ["6 months – 1 year", "1–3 years"]:
            return "Intermediate"
        else:
            return "Advanced"
    
    def to_prompt_string(self) -> str:
        """Convert symptoms to formatted string for AI prompt with enhanced profiling."""
        specific = f" - {self.specific_part}" if self.specific_part else ""
        name_str = f"{self.name}, a" if self.name else "A"
        
        prompt = f"""{name_str} {self.age}-year-old {self.gender.lower()} who trains {self.weekly_frequency.lower()} with {self.training_years.lower()} of experience in {self.primary_exercise.lower()} has reported:

USER PROFILE:
- Training Level: {self.get_training_level()}
- Training Frequency: {self.weekly_frequency}
- Primary Activity: {self.primary_exercise}

PAIN PRESENTATION:
- Affected area: {self.body_part}{specific} ({self.pain_side})
- Pain character: {', '.join(self.pain_types)}
- Severity: {self.pain_severity}/10 ({self.get_severity_level()})
- Onset: {self.pain_duration}
- Occurs: {', '.join(self.pain_occurrence)}
- Progression: {self.pain_progression}

PAIN MODIFIERS:
- Worse with: {', '.join(self.pain_worse_with) if self.pain_worse_with else 'Not specified'}
- Better with: {', '.join(self.pain_better_with) if self.pain_better_with else 'Not specified'}
- Movement triggers: {', '.join(self.movement_triggers) if self.movement_triggers else 'Not specified'}

ACTIVITY CONTEXT:
- Causative activity: {self.activity_context}
- Movement description: {self.activity_description or 'Not specified'}

SELF-MANAGEMENT:
- Methods tried: {', '.join(self.relief_methods) if self.relief_methods else 'None'}
- Effectiveness: {self.relief_effectiveness or 'N/A'}

CLINICAL ASSESSMENT:
- Pain localization: {self.pain_localization}
- DOMS differentiation: {self.doms_improvement or 'N/A'}
- Functional impact: {self.functional_impact}
- Red flags: {', '.join(self.red_flags) if self.red_flags else 'None reported'}
- Previous injuries: {self.previous_injuries}
"""
        
        if self.injury_details:
            prompt += f"- Injury history details: {self.injury_details}\\n"
        
        if self.additional_notes:
            prompt += f"\\nADDITIONAL NOTES: {self.additional_notes}\\n"
        
        return prompt


class RecoveryAdvice(BaseModel):
    """Model for structured AI recovery advice."""
    
    immediate_steps: List[str] = Field(..., description="Immediate recovery exercises/steps")
    preventive_strategies: List[str] = Field(..., description="Prevention strategies")
    movement_guidance: Optional[str] = Field(None, description="Movement mechanics guidance")
    professional_referral: bool = Field(False, description="Should user see a professional?")
    referral_urgency: Optional[str] = Field(None, description="Urgency level if referral needed")
    raw_response: str = Field(..., description="Raw AI response text")


class AssessmentSession(BaseModel):
    """Model for tracking user assessment session."""
    
    session_id: str = Field(..., description="Unique session identifier")
    assessment_count: int = Field(default=0, description="Number of assessments completed")
    current_step: int = Field(default=1, description="Current questionnaire step")
    symptoms: Optional[UserSymptoms] = Field(None, description="User symptoms data")
    advice: Optional[RecoveryAdvice] = Field(None, description="Generated recovery advice")
    has_paid: bool = Field(default=False, description="Whether user has paid for premium access")
    
    def can_access_results(self, free_limit: int = 1) -> bool:
        """Check if user can access results (within free limit or has paid)."""
        return self.has_paid or self.assessment_count < free_limit
    
    def increment_assessment_count(self):
        """Increment the assessment count."""
        self.assessment_count += 1


# Default values for initialization - Enhanced with new fields
DEFAULT_FORM_DATA = {
    # Screen 1: User Profile
    "name": None,
    "gender": None,
    "age": None,
    "primary_exercise": None,
    "training_years": None,
    "weekly_frequency": None,
    
    # Screen 2: Body Part & Pain Location
    "body_part": None,
    "specific_part": None,
    "pain_side": None,
    "pain_types": [],
    "clicking_with_pain": None,
    
    # Screen 3: Pain Details & Modifiers
    "pain_severity": 5,
    "pain_occurrence": [],
    "pain_duration": None,
    "other_pain_occurrence": None,
    "pain_worse_with": [],
    "pain_better_with": [],
    "pain_progression": None,
    
    # Screen 4: Movement & Activity
    "activity_context": None,
    "activity_description": None,
    "movement_triggers": [],
    
    # Screen 5: Relief & Impact
    "relief_methods": [],
    "relief_effectiveness": None,
    "pain_localization": None,
    "doms_improvement": None,
    "functional_impact": None,
    
    # Screen 6: Red Flags & History
    "red_flags": [],
    "other_red_flags": None,
    "previous_injuries": None,
    "injury_details": None,
    "additional_notes": None
}

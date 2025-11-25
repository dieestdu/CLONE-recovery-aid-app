"""
Data models for user input validation and type safety.
Uses Pydantic for data validation and structured data handling.
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, field_validator


class UserSymptoms(BaseModel):
    """Model for user symptom input data."""
    
    # Step 1: Body Part and Pain Type
    body_part: str = Field(..., description="Primary body part affected")
    specific_part: Optional[str] = Field(None, description="Specific area within body part")
    pain_types: List[str] = Field(..., min_items=1, description="Types of pain experienced")
    clicking_with_pain: Optional[str] = Field(None, description="If clicking/popping, is it painful?")
    
    # Step 2: Severity and Timing
    pain_severity: int = Field(..., ge=1, le=10, description="Pain severity on 1-10 scale")
    pain_occurrence: List[str] = Field(..., min_items=1, description="When pain occurs")
    pain_duration: str = Field(..., description="When pain started")
    other_pain_occurrence: Optional[str] = Field(None, description="Other pain occurrence details")
    
    # Step 3: Activity Context
    activity_context: str = Field(..., description="Activity that caused/worsens pain")
    activity_description: Optional[str] = Field(None, description="Detailed movement description")
    
    # Step 4: Relief and Impact
    relief_methods: List[str] = Field(default_factory=list, description="Methods tried for relief")
    relief_effectiveness: Optional[str] = Field(None, description="How effective relief methods are")
    pain_localization: str = Field(..., description="Localized or generalized pain")
    doms_improvement: Optional[str] = Field(None, description="Improvement with movement (DOMS check)")
    functional_impact: str = Field(..., description="Impact on daily activities/workouts")
    
    # Step 5: Red Flags and History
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
    
    def to_prompt_string(self) -> str:
        """Convert symptoms to formatted string for AI prompt."""
        specific = f" - {self.specific_part}" if self.specific_part else ""
        
        prompt = f"""The user has reported the following fitness-related issue:
- Affected body part: {self.body_part}{specific}
- Type of discomfort: {', '.join(self.pain_types)}
- Pain severity: {self.pain_severity}/10 ({self.get_severity_level()})
- Onset of pain: {self.pain_duration}
- Pain occurs: {', '.join(self.pain_occurrence)}
- Activity context: {self.activity_context}
- Movement description: {self.activity_description or 'Not specified'}
- Relief methods tried: {', '.join(self.relief_methods) if self.relief_methods else 'None'}
- Relief effectiveness: {self.relief_effectiveness or 'N/A'}
- Pain type: {self.pain_localization}
- DOMS improvement: {self.doms_improvement or 'N/A'}
- Functional impact: {self.functional_impact}
- Red flags: {', '.join(self.red_flags)}
- Previous injuries: {self.previous_injuries}
"""
        
        if self.injury_details:
            prompt += f"- Injury history details: {self.injury_details}\n"
        
        if self.additional_notes:
            prompt += f"- Additional context: {self.additional_notes}\n"
        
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


# Default values for initialization
DEFAULT_FORM_DATA = {
    "body_part": None,
    "specific_part": None,
    "pain_types": [],
    "clicking_with_pain": None,
    "pain_severity": 5,
    "pain_occurrence": [],
    "pain_duration": None,
    "other_pain_occurrence": None,
    "activity_context": None,
    "activity_description": None,
    "relief_methods": [],
    "relief_effectiveness": None,
    "pain_localization": None,
    "doms_improvement": None,
    "functional_impact": None,
    "red_flags": [],
    "other_red_flags": None,
    "previous_injuries": None,
    "injury_details": None,
    "additional_notes": None
}

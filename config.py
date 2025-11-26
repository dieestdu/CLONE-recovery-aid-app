"""
Configuration management for Recovery Aid App.
Loads environment variables and provides centralized access to app settings.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Application configuration class."""
    
    # OpenAI API Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")
    OPENAI_MAX_TOKENS = int(os.getenv("OPENAI_MAX_TOKENS", "1500"))
    OPENAI_TEMPERATURE = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))
    
    # Stripe Configuration (for future payment integration)
    STRIPE_API_KEY = os.getenv("STRIPE_API_KEY")
    STRIPE_PUBLISHABLE_KEY = os.getenv("STRIPE_PUBLISHABLE_KEY")
    
    # Application Settings
    APP_SECRET_KEY = os.getenv("APP_SECRET_KEY", "dev-secret-key-change-in-production")
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    
    # Feature Flags
    ENABLE_PAYMENT = os.getenv("ENABLE_PAYMENT", "false").lower() == "true"
    ENABLE_ANALYTICS = os.getenv("ENABLE_ANALYTICS", "false").lower() == "true"
    
    # Free Assessment Limit
    FREE_ASSESSMENT_LIMIT = 1
    
    # App Constants
    APP_TITLE = "Recovery Aid Finder"
    APP_ICON = "🏥"
    PAGE_LAYOUT = "wide"
    
    # Body Parts for Selection
    BODY_PARTS = [
        "Head & Neck",
        "Shoulder",
        "Upper Back (Traps, Scapulae, Lats)",
        "Lower Back (Center, Left, Right, All Low Back)",
        "Arm (Biceps, Triceps, Forearm)",
        "Hand & Wrist",
        "Elbow",
        "Hip & Groin",
        "Thigh (Quadriceps, Hamstrings, IT Band, Adductors, Abductors)",
        "Glutes",
        "Knee",
        "Lower Leg (Calf, Shin)",
        "Foot & Ankle (Achilles, Heel, Arch)"
    ]
    
    # Pain Types
    PAIN_TYPES = [
        "Sharp pain",
        "Dull ache",
        "Stiffness",
        "Swelling",
        "Tightness",
        "Tingling/numbness",
        "Burning sensation",
        "Throbbing",
        "Shooting pain",
        "Cramping",
        "Weakness",
        "Clicking/popping sound (with or without pain)"
    ]
    
    # Pain Occurrence Options
    PAIN_OCCURRENCE = [
        "During exercise",
        "After exercise",
        "All the time",
        "When waking up",
        "At night",
        "Other (specify)"
    ]
    
    # Pain Duration Options
    PAIN_DURATION = [
        "<24 hours ago",
        "1–3 days ago",
        "1 week ago",
        "More than 1 week ago"
    ]
    
    # Activity Types
    ACTIVITY_TYPES = [
        "Running",
        "Cycling",
        "Lifting weights",
        "Tennis/Pádel",
        "General sports",
        "Office work",
        "Other"
    ]
    
    # Relief Methods
    RELIEF_METHODS = [
        "Rest",
        "Ice/Heat",
        "Stretching",
        "Massage",
        "Anti-inflammatories",
        "Nothing tried yet"
    ]
    
    # Red Flags (symptoms requiring immediate medical attention)
    RED_FLAGS = [
        "No",
        "Sudden, severe swelling",
        "Inability to bear weight",
        "Persistent numbness or tingling",
        "Pain not improving after a week",
        "Fever or chills associated with the pain",
        "Recent trauma or injury to the area",
        "Other unusual symptoms"
    ]
    
    @classmethod
    def validate(cls):
        """Validate required configuration values."""
        if not cls.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY is not set. Please set it in your .env file or environment variables."
            )
        return True


# Validate configuration on import (only in production)
if Config.ENVIRONMENT == "production":
    Config.validate()

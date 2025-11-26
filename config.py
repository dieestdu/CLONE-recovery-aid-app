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
    
    # User Demographics & Training History
    GENDERS = ["Male", "Female"]
    
    PRIMARY_EXERCISE_TYPES = [
        "General fitness",
        "Strength training (powerlifting, bodybuilding)",
        "Endurance sports (running, cycling, swimming)",
        "Sport-specific training (tennis, football, basketball, etc.)",
        "No training",
        "Other"
    ]
    
    TRAINING_YEARS = [
        "Less than 6 months",
        "6 months – 1 year",
        "1–3 years",
        "3+ years"
    ]
    
    WEEKLY_FREQUENCY = [
        "1–2 times",
        "3–4 times",
        "5+ times"
    ]
    
    # Pain Specificity
    PAIN_SIDES = [
        "Unilateral - Left",
        "Unilateral - Right", 
        "Bilateral (both sides)"
    ]
    
    # Pain Modifiers
    PAIN_WORSE_WITH = [
        "Repetitive movements",
        "Heavy loads",
        "Sudden movements",
        "Sitting for long periods",
        "Standing for long periods",
        "Lying down",
        "First thing in morning",
        "End of day",
        "Cold weather",
        "Other"
    ]
    
    PAIN_BETTER_WITH = [
        "Warm-up",
        "Stretching",
        "Load reduction",
        "Rest",
        "Movement/activity",
        "Heat application",
        "Ice application",
        "Massage",
        "Other"
    ]
    
    PAIN_PROGRESSION = [
        "Gradually increasing",
        "Staying the same",
        "Improving"
    ]
    
    # Adaptive Movement Triggers by Body Region
    LOWER_BODY_TRIGGERS = [
        "Squatting",
        "Lunging",
        "Jumping",
        "Running",
        "Walking uphill",
        "Walking downhill",
        "Bending forward",
        "Stairs (ascending)",
        "Stairs (descending)",
        "Single-leg movements",
        "Cutting/pivoting",
        "Other"
    ]
    
    UPPER_BODY_TRIGGERS = [
        "Pressing movements (bench press, overhead press)",
        "Pulling movements (pull-ups, rows)",
        "Rotational movements (throwing, swinging)",
        "Overhead movements",
        "Repetitive typing/mouse use",
        "Carrying heavy objects",
        "Reaching behind back",
        "Other"
    ]
    
    SPINE_TRIGGERS = [
        "Bending forward",
        "Twisting/rotation",
        "Lifting from ground",
        "Sitting for long periods",
        "Standing for long periods",
        "Reaching overhead",
        "Carrying asymmetric loads",
        "Coughing/sneezing",
        "Other"
    ]
    
    # Body part categorization for adaptive triggers
    LOWER_BODY_PARTS = ["Knee", "Hip/Groin", "Ankle", "Thigh/Hamstring", "Glutes", "Lower Leg/Calf", "Foot"]
    UPPER_BODY_PARTS = ["Shoulder", "Arm/Bicep/Tricep", "Elbow", "Wrist", "Hand/Finger", "Upper Back"]
    SPINE_PARTS = ["Lower Back", "Neck", "Mid Back"]
    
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
    
    # Activity Context (what caused pain)
    ACTIVITY_CONTEXT = [
        "Strength training (squats, deadlifts, bench press, etc.)",
        "Running or jogging",
        "Sports activity (tennis, football, basketball, etc.)",
        "Sudden movement or twist",
        "Repetitive activity (typing, lifting, etc.)",
        "No specific activity - gradual onset",
        "Other"
    ]
    
    # Relief Methods
    RELIEF_METHODS = [
        "Rest",
        "Ice/Heat",
        "Stretching",
        "Massage",
        "Reduced intensity/volume",
        "Anti-inflammatories",
        "Nothing tried yet"
    ]
    
    # Red Flag Symptoms (requiring immediate attention)
    RED_FLAG_SYMPTOMS = [
        "No",
        "Severe swelling (hot, red, rapidly increasing)",
        "Complete inability to bear weight",
        "Persistent numbness, tingling, or loss of sensation",
        "Fever, chills, or systemic symptoms",
        "Recent significant trauma",
        "Pain worsening despite rest",
        "Neurological symptoms (weakness, coordination issues)",
        "Other unusual symptoms"
    ]
    
    # Old RED_FLAGS for backward compatibility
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

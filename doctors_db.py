"""
Doctor Recommendation System
Database and filtering logic for recommending doctors based on injury criteria
"""

# Doctor/Provider Database
DOCTORS = [
    {
        "id": 1,
        "name": "Dr. Sarah Johnson",
        "specialty": "Orthopedic Surgery",
        "body_parts": ["knee", "shoulder", "hip", "elbow"],
        "case_types": ["surgery", "consultation", "follow_up"],
        "age_range": {"min": 18, "max": 80},
        "sports_injury_only": False,
        "sports_injury_specialist": True,
        "auto_accept": 1,  # 1 = accepts, 0 = doesn't accept
        "liab_accept": 1,
        "mc_accept": 0,  # Workers comp
        "availability": "Mon-Fri 9AM-5PM"
    },
    {
        "id": 2,
        "name": "Dr. Michael Chen",
        "specialty": "Sports Medicine",
        "body_parts": ["knee", "shoulder", "ankle", "wrist"],
        "case_types": ["consultation", "treatment", "rehab"],
        "age_range": {"min": 15, "max": 50},
        "sports_injury_only": True,
        "sports_injury_specialist": True,
        "auto_accept": 1,
        "liab_accept": 0,
        "mc_accept": 1,
        "availability": "Tue-Thu 10AM-6PM"
    },
    {
        "id": 3,
        "name": "Dr. Emily Rodriguez",
        "specialty": "Physical Therapy",
        "body_parts": ["back", "neck", "shoulder", "knee"],
        "case_types": ["rehab", "therapy", "consultation"],
        "age_range": {"min": 12, "max": 90},
        "sports_injury_only": False,
        "sports_injury_specialist": True,
        "auto_accept": 0,
        "liab_accept": 1,
        "mc_accept": 1,
        "availability": "Mon-Wed-Fri 8AM-4PM"
    },
    {
        "id": 4,
        "name": "Dr. James Wilson",
        "specialty": "Neurology",
        "body_parts": ["head", "neck", "back", "brain"],
        "case_types": ["consultation", "diagnosis", "treatment"],
        "age_range": {"min": 20, "max": 85},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 1,
        "liab_accept": 1,
        "mc_accept": 0,
        "availability": "Mon-Tue-Thu 9AM-3PM"
    },
    {
        "id": 5,
        "name": "Dr. Lisa Park",
        "specialty": "Family Medicine",
        "body_parts": ["general", "back", "neck", "joints"],
        "case_types": ["consultation", "treatment", "checkup"],
        "age_range": {"min": 5, "max": 100},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 1,
        "liab_accept": 1,
        "mc_accept": 1,
        "availability": "Mon-Fri 8AM-6PM"
    },
    {
        "id": 6,
        "name": "Dr. Robert Taylor",
        "specialty": "Orthopedic Sports Medicine",
        "body_parts": ["shoulder", "knee", "elbow", "ankle"],
        "case_types": ["surgery", "consultation", "sports_injury"],
        "age_range": {"min": 16, "max": 60},
        "sports_injury_only": True,
        "sports_injury_specialist": True,
        "auto_accept": 1,
        "liab_accept": 1,
        "mc_accept": 0,
        "availability": "Wed-Fri 10AM-4PM"
    },
    {
        "id": 7,
        "name": "Dr. Amanda Foster",
        "specialty": "Chiropractic",
        "body_parts": ["back", "neck", "spine", "joints"],
        "case_types": ["treatment", "adjustment", "therapy"],
        "age_range": {"min": 18, "max": 75},
        "sports_injury_only": False,
        "sports_injury_specialist": True,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Tue-Thu-Sat 9AM-5PM"
    },
    {
        "id": 8,
        "name": "Dr. David Kumar",
        "specialty": "Pain Management",
        "body_parts": ["back", "neck", "joints", "chronic_pain"],
        "case_types": ["treatment", "consultation", "pain_management"],
        "age_range": {"min": 25, "max": 90},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 1,
        "liab_accept": 1,
        "mc_accept": 1,
        "availability": "Mon-Wed-Fri 10AM-6PM"
    }
]

# Body parts mapping for standardization
BODY_PARTS = [
    "head", "neck", "back", "shoulder", "elbow", "wrist", "hand",
    "hip", "knee", "ankle", "foot", "spine", "joints", "general",
    "brain", "chronic_pain"
]

# Case types mapping
CASE_TYPES = [
    "consultation", "diagnosis", "treatment", "surgery", "therapy",
    "rehab", "follow_up", "checkup", "pain_management", "sports_injury"
]

def normalize_input(user_input, valid_options):
    """Normalize user input to match database values"""
    user_input = user_input.lower().strip()
    for option in valid_options:
        if option in user_input or user_input in option:
            return option
    return user_input

def filter_doctors(body_part, case_type, age, is_sports_injury, is_auto_injury, is_liability_injury, is_workers_comp):
    """
    Filter doctors based on criteria

    Logic:
    1. Body part must be in doctor's body_parts
    2. Case type must be in doctor's case_types
    3. Age must be within doctor's age_range
    4. Sports injury logic:
       - If sports injury AND doctor doesn't see sports injuries → exclude
       - If sports injury AND doctor sees sports injuries only → include
       - If NOT sports injury AND doctor only sees sports injuries → exclude
       - If NOT sports injury AND doctor doesn't see sports only → include
    5. Same logic for auto_accept, liab_accept, mc_accept
    """
    recommendations = []

    for doctor in DOCTORS:
        # Check basic criteria
        if body_part not in doctor["body_parts"]:
            continue

        if case_type not in doctor["case_types"]:
            continue

        if not (doctor["age_range"]["min"] <= age <= doctor["age_range"]["max"]):
            continue

        # Sports injury logic
        if is_sports_injury:
            if not doctor["sports_injury_specialist"]:
                continue  # Don't recommend if doctor doesn't see sports injuries
        else:
            if doctor["sports_injury_only"]:
                continue  # Don't recommend sports-only doctors for non-sports injuries

        # Auto injury logic
        if is_auto_injury:
            if doctor["auto_accept"] == 0:
                continue  # Don't recommend if doctor doesn't accept auto cases
        else:
            if doctor["auto_accept"] == 1:  # Only exclude if they ONLY accept auto (but we don't have that field)
                pass  # For now, if they accept auto, they're fine for non-auto cases

        # Liability injury logic
        if is_liability_injury:
            if doctor["liab_accept"] == 0:
                continue  # Don't recommend if doctor doesn't accept liability cases
        else:
            if doctor["liab_accept"] == 1:  # Only exclude if they ONLY accept liability (but we don't have that field)
                pass  # For now, if they accept liability, they're fine for non-liability cases

        # Workers comp logic
        if is_workers_comp:
            if doctor["mc_accept"] == 0:
                continue  # Don't recommend if doctor doesn't accept workers comp cases
        else:
            if doctor["mc_accept"] == 1:  # Only exclude if they ONLY accept workers comp (but we don't have that field)
                pass  # For now, if they accept workers comp, they're fine for non-workers comp cases

        recommendations.append(doctor)

    return recommendations

def get_recommendations(answers):
    """Main function to get doctor recommendations based on user answers"""
    body_part = normalize_input(answers["body_part"], BODY_PARTS)
    case_type = normalize_input(answers["case_type"], CASE_TYPES)
    age = int(answers["age"])
    is_sports_injury = answers["sports_injury"].lower() in ["yes", "y", "true", "1"]
    is_auto_injury = answers["auto_injury"].lower() in ["yes", "y", "true", "1"]
    is_liability_injury = answers["liability_injury"].lower() in ["yes", "y", "true", "1"]
    is_workers_comp = answers["workers_comp"].lower() in ["yes", "y", "true", "1"]

    return filter_doctors(body_part, case_type, age, is_sports_injury,
                         is_auto_injury, is_liability_injury, is_workers_comp)
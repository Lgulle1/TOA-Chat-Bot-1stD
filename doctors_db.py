"""
Doctor Recommendation System
Database and filtering logic for recommending doctors based on injury criteria
"""

# Doctor/Provider Database
# Parsed from the provided real data
DOCTORS = [
    {
        "id": 1,
        "name": "Adams",
        "specialty": "Orthopedic",
        "body_parts": ["achilles", "ankle", "clavicle", "elbow", "hand", "shoulder", "wrist"],
        "case_types": ["fx", "pain", "prp", "revisions", "sfx"],
        "age_range": {"min": 0, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 1,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 2,
        "name": "Brodie",
        "specialty": "Orthopedic",
        "body_parts": ["achilles", "ankle", "foot", "heel", "toes"],
        "case_types": ["fx", "pain", "sfx"],
        "age_range": {"min": 12, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 3,
        "name": "Clough",
        "specialty": "Orthopedic",
        "body_parts": ["achilles", "clavicle", "knee", "shoulder"],
        "case_types": ["pain", "fx", "prp", "sfx"],
        "age_range": {"min": 12, "max": 85},
        "sports_injury_only": True,
        "sports_injury_specialist": True,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Sports injuries only"
    },
    {
        "id": 4,
        "name": "Codd",
        "specialty": "Orthopedic",
        "body_parts": ["clavicle", "elbow", "shoulder"],
        "case_types": ["pain", "sfx"],
        "age_range": {"min": 13, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 5,
        "name": "DeFontes",
        "specialty": "Orthopedic",
        "body_parts": ["achilles", "ankle", "foot", "heel", "toes"],
        "case_types": ["fx", "pain", "sfx"],
        "age_range": {"min": 12, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 6,
        "name": "Detterline",
        "specialty": "Orthopedic",
        "body_parts": ["achilles", "ankle", "clavicle", "elbow", "foot", "groin", "hand", "heel", "hip", "knee", "shin splints", "shoulder", "wrist"],
        "case_types": ["fx", "pain", "sfx", "revisions"],
        "age_range": {"min": 13, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": True,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 7,
        "name": "Hobart",
        "specialty": "Orthopedic",
        "body_parts": ["achilles", "ankle", "clavicle", "elbow", "foot", "groin", "hand", "heel", "hip", "knee", "low back", "neck", "pelvis", "shin splints", "shoulder", "toes", "wrist"],
        "case_types": ["fx", "pain", "sfx", "prp"],
        "age_range": {"min": 0, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 8,
        "name": "Langhammer",
        "specialty": "Orthopedic",
        "body_parts": ["elbow", "hand", "wrist"],
        "case_types": ["fx", "pain", "sfx"],
        "age_range": {"min": 3, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 1,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 9,
        "name": "Machi",
        "specialty": "Orthopedic",
        "body_parts": ["clavicle", "elbow", "groin", "hip", "knee", "shin splints", "shoulder"],
        "case_types": ["fx", "pain", "sfx"],
        "age_range": {"min": 12, "max": 85},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 10,
        "name": "Manson",
        "specialty": "Orthopedic",
        "body_parts": ["groin", "hip", "knee", "pelvis"],
        "case_types": ["fx", "pain", "sfx", "revisions"],
        "age_range": {"min": 40, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 11,
        "name": "Marion",
        "specialty": "Orthopedic",
        "body_parts": ["elbow", "hand", "wrist"],
        "case_types": ["fx", "sfx"],
        "age_range": {"min": 6, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 12,
        "name": "McCambridge",
        "specialty": "Orthopedic",
        "body_parts": ["achilles", "ankle", "clavicle", "elbow", "foot", "groin", "hand", "heel", "hip", "knee", "low back", "pelvis", "shin splints", "shoulder", "toes", "wrist"],
        "case_types": ["fx", "pain", "sfx"],
        "age_range": {"min": 1, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 13,
        "name": "Mulliken",
        "specialty": "Orthopedic",
        "body_parts": ["groin", "hip", "knee", "pelvis"],
        "case_types": ["fx", "pain", "sfx", "revisions"],
        "age_range": {"min": 40, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 14,
        "name": "Schroder",
        "specialty": "Orthopedic",
        "body_parts": ["groin", "hip", "knee", "pelvis", "shin splints"],
        "case_types": ["fx", "pain", "sfx", "revisions"],
        "age_range": {"min": 18, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 15,
        "name": "Shiu",
        "specialty": "Orthopedic",
        "body_parts": ["clavicle", "shoulder"],
        "case_types": ["fx", "pain", "sfx", "prp"],
        "age_range": {"min": 12, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 16,
        "name": "Steele",
        "specialty": "Orthopedic",
        "body_parts": ["groin", "hip", "knee", "pelvis"],
        "case_types": ["fx", "pain", "sfx", "revisions"],
        "age_range": {"min": 30, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 17,
        "name": "Tarantino",
        "specialty": "Orthopedic",
        "body_parts": ["ankle", "clavicle", "elbow", "foot", "groin", "hand", "heel", "hip", "knee", "pelvis", "shoulder", "toes", "wrist"],
        "case_types": ["fx", "sfx", "pain"],
        "age_range": {"min": 5, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 18,
        "name": "Tsay",
        "specialty": "Orthopedic",
        "body_parts": ["achilles", "ankle", "clavicle", "elbow", "foot", "groin", "hand", "heel", "hip", "knee", "low back", "neck", "pelvis", "shin splints", "shoulder", "toes", "wrist"],
        "case_types": ["fx", "pain", "sfx"],
        "age_range": {"min": 12, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": True,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 19,
        "name": "Winakur",
        "specialty": "Orthopedic",
        "body_parts": ["achilles", "ankle", "clavicle", "elbow", "foot", "groin", "heel", "hip", "knee", "shin splints", "shoulder", "wrist"],
        "case_types": ["fx", "pain", "sfx", "revisions"],
        "age_range": {"min": 6, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 0,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    },
    {
        "id": 20,
        "name": "Wolock",
        "specialty": "Orthopedic",
        "body_parts": ["clavicle", "elbow", "hand", "shoulder", "wrist"],
        "case_types": ["fx", "pain", "sfx", "prp"],
        "age_range": {"min": 0, "max": 200},
        "sports_injury_only": False,
        "sports_injury_specialist": False,
        "auto_accept": 1,
        "liab_accept": 0,
        "mc_accept": 0,
        "availability": "Available for most cases"
    }
]

# Body parts mapping for standardization
BODY_PARTS = [
    "achilles", "ankle", "clavicle", "elbow", "foot", "groin",
    "hand", "heel", "hip", "knee", "low back", "neck", "pelvis",
    "shin splints", "shoulder", "toes", "wrist"
]

# Case types mapping
CASE_TYPES = [
    "fx", "pain", "prp", "revisions", "sfx"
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
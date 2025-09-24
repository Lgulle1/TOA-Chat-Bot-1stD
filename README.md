# Doctor Recommendation Chatbot

A conversational AI system that recommends doctors based on injury criteria including body part, case type, age, sports injury status, and insurance acceptance.

## Features

- **Body Part Matching**: Recommends doctors who treat specific body parts
- **Case Type Filtering**: Matches doctors based on case types (fx, pain, sfx, etc.)
- **Age Range Checking**: Ensures doctors are appropriate for patient's age
- **Sports Injury Logic**: Handles sports-only doctors and sports injury specialists
- **Insurance Acceptance**: Filters based on auto, liability, and workers' comp acceptance
- **Real-time Recommendations**: Provides instant recommendations based on user input

## How It Works

The system uses the following logic:
1. **Sports Injury**:
   - If sports injury AND doctor doesn't see sports injuries → exclude
   - If sports injury AND doctor sees sports injuries only → include
   - If NOT sports injury AND doctor only sees sports injuries → exclude
   - If NOT sports injury AND doctor doesn't see sports only → include

2. **Insurance Acceptance**: Same logic applies for auto, liability, and workers' comp cases

## Usage

### Command Line Interface

Run the chatbot:
```bash
python3 doctor_chatbot.py
```

The chatbot will ask you a series of questions:
1. What body part is injured?
2. What type of case is this?
3. What is your age?
4. Was this a sports injury?
5. Was this an auto injury?
6. Was this a liability injury?
7. Was this a workers' compensation injury?

After answering, it will provide doctor recommendations.

### Testing

Run the test script to see example recommendations:
```bash
python3 test_chatbot.py
```

## Database

The system uses a database of 20+ doctors with real data including:
- Provider names
- Specialties (all Orthopedic)
- Body parts treated
- Case types handled
- Age ranges
- Sports injury capabilities
- Insurance acceptance criteria

## Files

- `doctors_db.py`: Contains the doctor database and filtering logic
- `doctor_chatbot.py`: Main chatbot interface
- `test_chatbot.py`: Test script with example cases
- `web_app.py`: Flask web application (requires Flask to run)
- `templates/index.html`: HTML template for web interface

## Example Output

```
🤖 Welcome to the Doctor Recommendation Chatbot!
I'll ask you a few questions to help recommend the right doctor for your injury.

Question 1/7:
💡 Examples: achilles, ankle, clavicle, elbow, foot, groin, hand, heel, hip, knee, low back, neck, pelvis, shin splints, shoulder, toes, wrist

What body part is injured? (e.g., knee, shoulder, back, head, neck, etc.): knee

Question 2/7:
💡 Examples: fx, pain, prp, revisions, sfx

What type of case is this? (e.g., consultation, treatment, surgery, therapy, rehab, etc.): pain

...

✅ Found 3 doctor(s) that match your criteria:

1. 🏥 Clough
   Specialty: Orthopedic
   Body Parts: achilles, clavicle, knee, shoulder
   Case Types: pain, fx, prp, sfx
   Age Range: 12-85 years
   Availability: Sports injuries only
   Accepts: Sports Injuries
   ⚠️  Sports injuries only

...
```

## Customization

To add more doctors or modify criteria, edit the `DOCTORS` list in `doctors_db.py`.

## Requirements

- Python 3.6+
- No external dependencies for command-line version
- Flask required for web interface
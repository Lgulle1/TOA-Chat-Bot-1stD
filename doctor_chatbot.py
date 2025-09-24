#!/usr/bin/env python3
"""
Doctor Recommendation Chatbot
A conversational interface for recommending doctors based on injury criteria
"""

from doctors_db import get_recommendations, DOCTORS

class DoctorChatbot:
    def __init__(self):
        self.answers = {}
        self.questions = [
            {
                "key": "body_part",
                "question": "What body part is injured? (e.g., knee, shoulder, back, head, neck, etc.): ",
                "validation": lambda x: x.lower().strip(),
                "examples": "knee, shoulder, back, head, neck, elbow, wrist, hip, ankle, foot, spine, general"
            },
            {
                "key": "case_type",
                "question": "What type of case is this? (e.g., consultation, treatment, surgery, therapy, rehab, etc.): ",
                "validation": lambda x: x.lower().strip(),
                "examples": "consultation, treatment, surgery, therapy, rehab, diagnosis, follow_up"
            },
            {
                "key": "age",
                "question": "What is your age?: ",
                "validation": lambda x: int(x.strip()),
                "examples": "25, 30, 45, etc."
            },
            {
                "key": "sports_injury",
                "question": "Was this a sports injury? (yes/no): ",
                "validation": lambda x: x.lower().strip(),
                "examples": "yes, no, y, n"
            },
            {
                "key": "auto_injury",
                "question": "Was this an auto injury? (yes/no): ",
                "validation": lambda x: x.lower().strip(),
                "examples": "yes, no, y, n"
            },
            {
                "key": "liability_injury",
                "question": "Was this a liability injury? (yes/no): ",
                "validation": lambda x: x.lower().strip(),
                "examples": "yes, no, y, n"
            },
            {
                "key": "workers_comp",
                "question": "Was this a workers' compensation injury? (yes/no): ",
                "validation": lambda x: x.lower().strip(),
                "examples": "yes, no, y, n"
            }
        ]

    def start_conversation(self):
        """Start the doctor recommendation conversation"""
        print("🤖 Welcome to the Doctor Recommendation Chatbot!")
        print("I'll ask you a few questions to help recommend the right doctor for your injury.\n")

        for i, q_info in enumerate(self.questions, 1):
            print(f"Question {i}/{len(self.questions)}:")
            print(f"💡 Examples: {q_info['examples']}")

            while True:
                try:
                    answer = input(q_info['question']).strip()
                    if not answer:
                        print("Please provide an answer.")
                        continue

                    validated_answer = q_info['validation'](answer)
                    self.answers[q_info['key']] = validated_answer
                    break

                except ValueError:
                    print(f"Invalid input. Please try again.")
                except KeyboardInterrupt:
                    print("\n\n👋 Goodbye! Thanks for using the Doctor Recommendation Chatbot.")
                    return

        print("\n🔍 Analyzing your information...")
        self.get_and_display_recommendations()

    def get_and_display_recommendations(self):
        """Get recommendations and display them"""
        try:
            recommendations = get_recommendations(self.answers)

            if recommendations:
                print(f"\n✅ Found {len(recommendations)} doctor(s) that match your criteria:\n")

                for i, doctor in enumerate(recommendations, 1):
                    print(f"{i}. 🏥 {doctor['name']}")
                    print(f"   Specialty: {doctor['specialty']}")
                    print(f"   Body Parts: {', '.join(doctor['body_parts'])}")
                    print(f"   Case Types: {', '.join(doctor['case_types'])}")
                    print(f"   Age Range: {doctor['age_range']['min']}-{doctor['age_range']['max']} years")
                    print(f"   Availability: {doctor['availability']}")

                    # Show acceptance information
                    acceptances = []
                    if doctor['auto_accept']:
                        acceptances.append("Auto Injury")
                    if doctor['liab_accept']:
                        acceptances.append("Liability")
                    if doctor['mc_accept']:
                        acceptances.append("Workers Comp")
                    if doctor['sports_injury_specialist']:
                        acceptances.append("Sports Injuries")

                    if acceptances:
                        print(f"   Accepts: {', '.join(acceptances)}")
                    else:
                        print("   Accepts: General cases only")
                    # Sports injury information
                    if doctor['sports_injury_only']:
                        print("   ⚠️  Sports injuries only")
                    elif doctor['sports_injury_specialist']:
                        print("   🏃 Sports injury specialist")

                    print()

            else:
                print("\n❌ Sorry, no doctors match your specific criteria.")
                print("💡 Suggestions:")
                print("   - Try broadening your search criteria")
                print("   - Consider consulting with a general practitioner first")
                print("   - Check with your insurance provider for in-network doctors")

        except Exception as e:
            print(f"\n❌ Error getting recommendations: {str(e)}")
            print("Please try again or contact support.")

    def run(self):
        """Main method to run the chatbot"""
        try:
            self.start_conversation()
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thanks for using the Doctor Recommendation Chatbot.")
        except Exception as e:
            print(f"\n❌ An error occurred: {str(e)}")

def main():
    """Main entry point"""
    chatbot = DoctorChatbot()
    chatbot.run()

if __name__ == "__main__":
    main()
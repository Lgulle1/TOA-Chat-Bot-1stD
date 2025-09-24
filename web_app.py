#!/usr/bin/env python3
"""
Web interface for Doctor Recommendation Chatbot
"""

from flask import Flask, render_template, request, jsonify
from doctors_db import get_recommendations

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    try:
        # Get form data
        answers = {
            "body_part": request.form.get('body_part', ''),
            "case_type": request.form.get('case_type', ''),
            "age": request.form.get('age', ''),
            "sports_injury": request.form.get('sports_injury', ''),
            "auto_injury": request.form.get('auto_injury', ''),
            "liability_injury": request.form.get('liability_injury', ''),
            "workers_comp": request.form.get('workers_comp', '')
        }

        # Get recommendations
        recommendations = get_recommendations(answers)

        # Format recommendations for display
        formatted_recommendations = []
        for doctor in recommendations:
            formatted_recommendations.append({
                'name': doctor['name'],
                'specialty': doctor['specialty'],
                'body_parts': ', '.join(doctor['body_parts']),
                'case_types': ', '.join(doctor['case_types']),
                'age_range': f"{doctor['age_range']['min']}-{doctor['age_range']['max']}",
                'availability': doctor['availability'],
                'accepts': get_acceptance_info(doctor),
                'sports_info': get_sports_info(doctor)
            })

        return jsonify({
            'success': True,
            'recommendations': formatted_recommendations,
            'count': len(formatted_recommendations)
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

def get_acceptance_info(doctor):
    """Get acceptance information for display"""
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
        return ', '.join(acceptances)
    else:
        return "General cases only"

def get_sports_info(doctor):
    """Get sports injury information for display"""
    if doctor['sports_injury_only']:
        return "⚠️ Sports injuries only"
    elif doctor['sports_injury_specialist']:
        return "🏃 Sports injury specialist"
    else:
        return ""

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
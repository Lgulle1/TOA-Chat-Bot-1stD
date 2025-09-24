#!/usr/bin/env python3
"""
Test script for the doctor recommendation system
"""

from doctors_db import get_recommendations

# Test case 1: Knee injury, pain, age 30, sports injury, no auto/liability/workers comp
test_answers = {
    "body_part": "knee",
    "case_type": "pain",
    "age": "30",
    "sports_injury": "yes",
    "auto_injury": "no",
    "liability_injury": "no",
    "workers_comp": "no"
}

print("Test Case 1: Knee pain, 30-year-old, sports injury")
recommendations = get_recommendations(test_answers)
print(f"Found {len(recommendations)} recommendations:")
for rec in recommendations:
    print(f"- {rec['name']}: {rec['specialty']}")

print("\n" + "="*50 + "\n")

# Test case 2: Shoulder injury, fx, age 25, no sports, auto injury
test_answers2 = {
    "body_part": "shoulder",
    "case_type": "fx",
    "age": "25",
    "sports_injury": "no",
    "auto_injury": "yes",
    "liability_injury": "no",
    "workers_comp": "no"
}

print("Test Case 2: Shoulder fracture, 25-year-old, auto injury")
recommendations2 = get_recommendations(test_answers2)
print(f"Found {len(recommendations2)} recommendations:")
for rec in recommendations2:
    print(f"- {rec['name']}: {rec['specialty']} (Auto accept: {rec['auto_accept']})")

print("\n" + "="*50 + "\n")

# Test case 3: Low back pain, age 45, no sports, liability injury
test_answers3 = {
    "body_part": "low back",
    "case_type": "pain",
    "age": "45",
    "sports_injury": "no",
    "auto_injury": "no",
    "liability_injury": "yes",
    "workers_comp": "no"
}

print("Test Case 3: Low back pain, 45-year-old, liability injury")
recommendations3 = get_recommendations(test_answers3)
print(f"Found {len(recommendations3)} recommendations:")
for rec in recommendations3:
    print(f"- {rec['name']}: {rec['specialty']} (Liability accept: {rec['liab_accept']})")
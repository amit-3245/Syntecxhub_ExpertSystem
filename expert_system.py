"""
expert_system.py

Advanced Inference Engine
"""

from rules import RULES


class ExpertSystem:

    def __init__(self):
        self.rules = RULES

    def diagnose(self, user_symptoms):

        user_symptoms = [s.lower().strip() for s in user_symptoms]

        results = []

        for rule in self.rules:

            matched = []

            for symptom in rule["symptoms"]:

                if symptom.lower() in user_symptoms:
                    matched.append(symptom)

            score = len(matched)
            confidence = (score / len(rule["symptoms"])) * 100

            if score > 0:
                results.append({
                    "disease": rule["disease"],
                    "matched_symptoms": matched,
                    "total_symptoms": len(rule["symptoms"]),
                    "confidence": confidence,
                    "recommendation": rule["recommendation"]
                })

        results.sort(key=lambda x: x["confidence"], reverse=True)

        return results
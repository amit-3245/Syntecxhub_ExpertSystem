"""
rules.py

Knowledge Base for Rule-Based Expert System
"""

RULES = [

    {
        "disease": "Flu",
        "symptoms": [
            "fever",
            "cough",
            "body pain"
        ],
        "recommendation": [
            "Take proper rest",
            "Drink plenty of water",
            "Consult a doctor if symptoms worsen"
        ]
    },

    {
        "disease": "Common Cold",
        "symptoms": [
            "sneezing",
            "runny nose",
            "cough"
        ],
        "recommendation": [
            "Drink warm fluids",
            "Take sufficient rest",
            "Avoid cold food"
        ]
    },

    {
        "disease": "Migraine",
        "symptoms": [
            "headache",
            "nausea",
            "sensitivity to light"
        ],
        "recommendation": [
            "Rest in a dark room",
            "Drink water",
            "Consult a neurologist if frequent"
        ]
    },

    {
        "disease": "Diabetes",
        "symptoms": [
            "frequent urination",
            "increased thirst",
            "weight loss"
        ],
        "recommendation": [
            "Check blood sugar level",
            "Consult an endocrinologist",
            "Maintain a healthy diet"
        ]
    },

    {
        "disease": "Tuberculosis",
        "symptoms": [
            "persistent cough",
            "weight loss",
            "night sweats"
        ],
        "recommendation": [
            "Visit a chest specialist",
            "Take prescribed medication",
            "Avoid close contact with others"
        ]
    },

    {
        "disease": "Heart Disease",
        "symptoms": [
            "chest pain",
            "shortness of breath",
            "fatigue"
        ],
        "recommendation": [
            "Seek immediate medical attention",
            "Avoid physical exertion",
            "Consult a cardiologist"
        ]
    },

    {
        "disease": "Dengue",
        "symptoms": [
            "high fever",
            "joint pain",
            "skin rash"
        ],
        "recommendation": [
            "Drink plenty of fluids",
            "Monitor platelet count",
            "Visit a hospital immediately"
        ]
    },

    {
        "disease": "COVID-19",
        "symptoms": [
            "fever",
            "dry cough",
            "loss of smell"
        ],
        "recommendation": [
            "Isolate yourself",
            "Consult a doctor",
            "Monitor oxygen level"
        ]
    }

]
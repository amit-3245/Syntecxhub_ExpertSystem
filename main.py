from expert_system import ExpertSystem


def get_user_symptoms():

    print("\nEnter your symptoms.")
    print("Type 'done' when finished.\n")

    symptoms = []

    while True:

        symptom = input("Symptom : ").strip().lower()

        if symptom == "done":
            break

        if symptom:
            symptoms.append(symptom)

    return symptoms


def display_results(results):

    if not results:
        print("\nNo matching disease found.")
        return

    print("\n" + "=" * 60)
    print("             EXPERT SYSTEM REPORT")
    print("=" * 60)

    for index, result in enumerate(results[:3], start=1):

        print(f"\nPrediction #{index}")

        print(f"Disease      : {result['disease']}")
        print(f"Confidence   : {result['confidence']:.0f}%")

        print("\nMatched Symptoms")

        for symptom in result["matched_symptoms"]:
            print(f"✔ {symptom.title()}")

        print("\nRecommendation")

        for advice in result["recommendation"]:
            print(f"• {advice}")

        print("-" * 60)

    print("\nThis system is for educational purposes only.")
    print("Always consult a qualified medical professional.")


def main():

    print("=" * 60)
    print("     RULE-BASED MEDICAL EXPERT SYSTEM")
    print("=" * 60)

    system = ExpertSystem()

    symptoms = get_user_symptoms()

    results = system.diagnose(symptoms)

    display_results(results)


if __name__ == "__main__":
    main()
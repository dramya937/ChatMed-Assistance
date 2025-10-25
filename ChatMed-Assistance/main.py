from src.safety import is_high_risk
from src.inference import generate_draft
from src.openai_adapter import refine_answer

def main():
    question = input("Enter your medical question: ").strip()
    if not question:
        print("No question entered.")
        return

    # Check high-risk
    if is_high_risk(question):
        print("🚨 High-risk symptoms detected! Seek emergency care immediately.")
        return

    draft = generate_draft(question)
    print("\n🧠 Transformer Draft (Simulated):")
    print(draft)

    polished = refine_answer(draft)
    print("\n💬 GPT-4 Polished Answer (Simulated):")
    print(polished)

if __name__ == "__main__":
    main()

import random

# Simulated Transformer draft answer
def generate_draft(question: str) -> str:
    sample_drafts = [
        "Mild headaches can often be managed with rest, hydration, and over-the-counter medication.",
        "A balanced diet, regular exercise, and stress management can improve overall health.",
        "Persistent coughs lasting more than 3 weeks should be evaluated by a healthcare professional."
    ]
    return random.choice(sample_drafts)

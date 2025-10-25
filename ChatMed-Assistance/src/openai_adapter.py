import random

# Mock GPT-4 refinement
def refine_answer(draft: str) -> str:
    sample_polished = [
        "Headaches can arise from dehydration, eye strain, or stress. Try resting, staying hydrated, and using mild pain relievers. "
        "If pain persists or worsens, consult a healthcare professional. _Educational only._",

        "To support overall health, maintain balanced meals, regular activity, and proper rest. "
        "Persistent symptoms should be reviewed by a doctor. _Educational only._",

        "A cough lasting more than a few weeks could be due to allergies or infection. Stay hydrated and see a clinician if persistent. _Educational only._"
    ]
    return random.choice(sample_polished)

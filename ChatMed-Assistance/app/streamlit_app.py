import streamlit as st
from src.safety import is_high_risk
import random

st.set_page_config(page_title="ChatMed Assist Demo", page_icon="🩺", layout="centered")
st.title("🩺 ChatMed Assist — Demo Q&A Bot (Mock Mode)")
st.markdown(
    "This demo simulates the behavior of ChatMed Assist without real API calls.\n"
    "_For educational and illustrative use only._"
)

# Input box
question = st.text_area("Enter your medical question:", placeholder="e.g. What should I do if I have a headache?")

if st.button("Get Answer") and question.strip():
    st.divider()

    # Check high-risk
    if is_high_risk(question):
        st.error("🚨 Your question may describe urgent or severe symptoms. Please seek emergency medical care immediately.")
        st.stop()

    # Simulate draft generation (Transformer)
    draft_samples = [
        "Mild headaches can often be managed with rest, hydration, and over-the-counter medication.",
        "A balanced diet, regular exercise, and stress management can improve overall health.",
        "Persistent coughs lasting more than 3 weeks should be evaluated by a healthcare professional."
    ]
    draft = random.choice(draft_samples)
    st.subheader("🧠 Transformer Draft (Simulated)")
    st.info(draft)

    # Simulate GPT-4 refinement
    polished_samples = [
        "Headaches can arise from dehydration, eye strain, or stress. Try resting, staying hydrated, and using mild pain relievers. "
        "If pain persists, worsens, or is accompanied by other symptoms like vision changes or fever, please seek medical attention. "
        "_This information is educational and not medical advice._",

        "To support better well-being, aim for balanced meals, regular physical activity, and adequate sleep. "
        "If you notice ongoing fatigue or changes in weight, consult a healthcare professional. "
        "_This is educational information, not medical advice._",

        "A cough that lasts more than a few weeks could be due to allergies, asthma, or infection. "
        "Stay hydrated, avoid irritants, and see a clinician if it doesn’t improve. "
        "_This is for educational purposes only._"
    ]
    final_answer = random.choice(polished_samples)

    st.subheader("💬 Final GPT-4 Polished Answer (Simulated)")
    st.success(final_answer)

    st.markdown("---")
    st.caption("⚠️ This demo uses mock responses. ChatMed Assist is not a diagnostic tool and should not replace professional medical care.")

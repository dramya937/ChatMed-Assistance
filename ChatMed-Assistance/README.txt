=
ChatMed Assist: Transformer-Powered Medical Q&A Bot (Lightweight Demo)
=====================================================================

This repository contains a lightweight, demo-ready implementation of ChatMed Assist.
It includes a tiny toy dataset and scripts that show how to fine-tune a transformer,
generate a draft answer locally, and then polish the draft with OpenAI API calls.

Quick start
-----------
1. Create and activate a virtual environment:
   python -m venv .venv
   source .venv/bin/activate   # macOS/Linux
   .\.venv\Scripts\activate  # Windows

2. Install dependencies:
   pip install -r requirements.txt

3. Run the Streamlit demo (mock mode):
   pip install streamlit
   streamlit run app/streamlit_app.py

   - Enter your medical question in the text area.
   - Draft answers and polished responses are simulated.
   - High-risk questions trigger emergency warnings.
   - No OpenAI API key is required.

4. (Optional) Run a tiny fine-tune (toy dataset):
   python src/train_finetune.py
   # This will train for 1 epoch on the tiny dataset and save a model to models/chatmed-t5-toy/

Safety
------
- This tool is for educational/informational purposes only and not a substitute for medical advice.
- High-risk queries (e.g., chest pain, trouble breathing) will trigger an emergency escalation message.
- Do not include patient-identifiable information in the dataset.

License
-------
Demo code for educational use.

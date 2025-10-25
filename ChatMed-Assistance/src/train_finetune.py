import os
from src.utils import load_config

def train_toy_model():
    config = load_config()
    # This is a placeholder for demo purposes
    print(f"Training model {config['hf_model_base']} for {config['train_epochs']} epoch(s) on toy dataset...")
    os.makedirs("models/chatmed-t5-toy", exist_ok=True)
    print("Model saved to models/chatmed-t5-toy (simulated).")

if __name__ == "__main__":
    train_toy_model()

"""
demo_chatbot.py
A fully working DEMO version of the chatbot — no API key needed.
Uses rule-based responses to simulate AI chatbot behavior.
Use this to test the project before connecting OpenAI API.
"""

import random
import time

RESPONSES = {
    "hello":    ["Hi there! How can I help you today?", "Hello! What's on your mind?"],
    "how are":  ["I'm doing great, thanks for asking! How about you?"],
    "your name":["I'm GenAI Chatbot, built using OpenAI GPT-3.5!", "You can call me GenBot!"],
    "help":     ["Sure! Ask me anything — I'm here to assist you."],
    "bye":      ["Goodbye! Have a great day! 👋", "See you next time!"],
    "python":   ["Python is a versatile language great for AI, data science, and backend development!"],
    "ai":       ["AI stands for Artificial Intelligence — machines simulating human-like intelligence!"],
    "machine learning": ["Machine learning is a subset of AI where models learn patterns from data!"],
    "default":  [
        "That's an interesting question! Let me think about it...",
        "Great point! Here's what I know about that topic...",
        "I'd recommend looking into this further for a detailed answer!",
    ]
}

def get_response(user_input):
    user_input_lower = user_input.lower()
    for key, replies in RESPONSES.items():
        if key in user_input_lower:
            return random.choice(replies)
    return random.choice(RESPONSES["default"])

def run_demo():
    print("="*50)
    print("   GenAI Chatbot — DEMO MODE (No API Key)")
    print("="*50)
    print("Type 'quit' to exit\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit", "q"):
            print("Bot: Goodbye! 👋")
            break
        if not user_input:
            continue
        time.sleep(0.4)  # Simulates response delay
        print(f"Bot: {get_response(user_input)}\n")

if __name__ == "__main__":
    run_demo()

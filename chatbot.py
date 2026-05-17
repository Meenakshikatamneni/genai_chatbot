"""
chatbot.py
A Generative AI Chatbot using OpenAI API with optimized prompt engineering.
Supports multi-turn conversation with memory of the last N exchanges.
"""

import os
from openai import OpenAI

# ── Configuration ─────────────────────────────────────────────
API_KEY        = os.getenv("OPENAI_API_KEY", "your-api-key-here")
MODEL          = "gpt-3.5-turbo"
MAX_HISTORY    = 10        # Keep last N user+assistant turns
MAX_TOKENS     = 500
TEMPERATURE    = 0.7

# ── System Prompt (Prompt Engineering) ────────────────────────
SYSTEM_PROMPT = """
You are a helpful, friendly, and concise AI assistant.
Your role is to answer user questions clearly and accurately.

Guidelines:
- Keep responses short and to the point (under 5 sentences unless asked for more).
- If you do not know the answer, say "I'm not sure, but here's what I know..."
- Always be polite and professional.
- For code questions, provide a working example with a brief explanation.
- Do not make up facts or statistics.
"""

# ── Chatbot Class ──────────────────────────────────────────────
class GenAIChatbot:
    def __init__(self):
        self.client  = OpenAI(api_key=API_KEY)
        self.history = []   # Stores {"role": ..., "content": ...} dicts

    def _build_messages(self, user_input):
        """Builds message array with system prompt + conversation history."""
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages += self.history[-MAX_HISTORY:]          # Rolling window
        messages.append({"role": "user", "content": user_input})
        return messages

    def chat(self, user_input):
        """Sends user input to OpenAI and returns the assistant response."""
        if not user_input.strip():
            return "Please enter a valid message."

        messages = self._build_messages(user_input)

        try:
            response = self.client.chat.completions.create(
                model       = MODEL,
                messages    = messages,
                max_tokens  = MAX_TOKENS,
                temperature = TEMPERATURE,
            )
            reply = response.choices[0].message.content.strip()

            # Save turn to history
            self.history.append({"role": "user",      "content": user_input})
            self.history.append({"role": "assistant",  "content": reply})

            return reply

        except Exception as e:
            return f"[Error] Could not get response: {str(e)}"

    def reset(self):
        """Clears conversation history."""
        self.history = []
        print("Conversation history cleared.\n")


# ── CLI Runner ─────────────────────────────────────────────────
def run_cli():
    print("="*50)
    print("     GenAI Chatbot — Powered by OpenAI GPT")
    print("="*50)
    print("Commands: type 'quit' to exit | 'reset' to clear history\n")

    bot = GenAIChatbot()

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye! 👋")
            break
        elif user_input.lower() == "reset":
            bot.reset()
            continue
        elif not user_input:
            continue

        response = bot.chat(user_input)
        print(f"\nBot: {response}\n")


if __name__ == "__main__":
    run_cli()

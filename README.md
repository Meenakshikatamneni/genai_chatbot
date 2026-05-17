# 🤖 Generative AI Chatbot — Powered by OpenAI GPT

A conversational AI chatbot built using **OpenAI's GPT-3.5 API** with multi-turn memory, optimized system prompts, and a demo mode that works without any API key.

---

## 📌 Features
- 🧠 Multi-turn conversation memory (remembers last 10 exchanges)
- ✍️ Optimized system prompt for accurate, concise responses
- 🔁 Conversation reset command
- 🧪 Demo mode — works without an OpenAI API key
- 🔒 API key loaded from environment variable (secure)

---

## 🛠️ Tech Stack
| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| AI Model | OpenAI GPT-3.5-turbo |
| API | OpenAI REST API (v1/chat/completions) |
| Config | python-dotenv |

---

## 📁 Project Structure
```
genai_chatbot/
│
├── chatbot.py          # Main chatbot with OpenAI API integration
├── demo_chatbot.py     # Demo version — no API key needed
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
└── README.md
```

---

## ⚙️ How to Run

### Option A — Demo Mode (No API Key Required)
```bash
git clone https://github.com/YOUR_USERNAME/genai-chatbot.git
cd genai-chatbot
pip install -r requirements.txt
python demo_chatbot.py
```

### Option B — Full Mode with OpenAI API
```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/genai-chatbot.git
cd genai-chatbot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up your API key
cp .env.example .env
# Edit .env and add your OpenAI API key

# 4. Run the chatbot
python chatbot.py
```

---

## 💬 Sample Conversation
```
==================================================
     GenAI Chatbot — Powered by OpenAI GPT
==================================================
Type 'quit' to exit | 'reset' to clear history

You: What is machine learning?

Bot: Machine learning is a branch of AI where algorithms learn patterns 
from data to make predictions or decisions without being explicitly programmed. 
Common examples include spam detection, image recognition, and recommendation systems.

You: Give me a Python example of linear regression

Bot: Here's a simple example using scikit-learn:

    from sklearn.linear_model import LinearRegression
    import numpy as np

    X = np.array([[1], [2], [3], [4]])
    y = np.array([2, 4, 6, 8])

    model = LinearRegression().fit(X, y)
    print(model.predict([[5]]))  # Output: [10.]

You: quit
Goodbye! 👋
```

---

## 🔐 Prompt Engineering Highlights
The system prompt is designed to:
- Keep responses **concise and accurate**
- Handle **unknown questions** gracefully
- Provide **working code examples** for technical queries
- Maintain a **professional and friendly** tone

---

## 👩‍💻 Author
**Vindhya Meenakshi Katamneni**  
B.Tech CSE | 2026 Passout  
📧 meenakshikatamneni@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/meenakshikatamneni)

# 🗨️ Developer Assistant Chatbot

A Python-based chatbot that leverages the **OpenAI API** to simulate a helpful software developer assistant.  
The chatbot runs in the terminal, maintains conversation history, and saves chats with timestamps to a file.

---

## 🔎 Overview
This project demonstrates applied usage of **Large Language Models (LLMs)** for interactive assistance.  
It integrates OpenAI’s `chat.completions` endpoint into a simple CLI application, showing how to manage prompts, role context, and conversation history.

---

## ✨ Features
- Interactive terminal-based chatbot  
- Powered by the **OpenAI GPT API** (`gpt-4o-mini` by default)  
- Configurable system role (default: *"You are a helpful software developer assistant."*)  
- Saves conversations with timestamps into `chat_history.txt`  
- Simple `.env` setup for API key management  

---

## 🛠️ Prerequisites
- Python **3.8+**  
- OpenAI API key ([obtain here](https://platform.openai.com/))  

---

## 📂 Project Structure
```
chatbot-main/
│
├── main.py              # Core chatbot script
├── chat_history.txt     # Saved conversation history (ignored in .gitignore)
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment variable file
└── README.md            # Project documentation
```

---

## ⚙️ Setup
1. Install required dependencies:  
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the project root and insert your OpenAI API key:  
   ```
   OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
   ```

---

## ▶️ Usage
Run the chatbot in the terminal:
```bash
python main.py
```

---

## 📊 Example Session
```
Welcome to the Chatbot! Type 'quit' to exit.
User: Hi How are you?
AI: Hello! I'm here and ready to help you with any questions or tasks you have. How can I assist you today?

User: What are your thoughts about sustainability and technology?
AI: Sustainability and technology are increasingly intertwined...
```

All conversations are automatically saved in `chat_history.txt` with timestamps.

---

## 📦 Requirements
```
openai>=1.0.0
python-dotenv>=1.0.0
```

---

## 🚀 Future Work
- Add a lightweight web interface (Flask or Streamlit)  
- Enable multiple system roles (teacher, analyst, researcher)  
- Dockerize for easier deployment and sharing  

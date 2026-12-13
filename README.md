# ✦ Atelier AI – Intelligent Q&A Assistant

A modern AI-powered Question & Answer chatbot built using **Python, Streamlit, LangChain, and Groq**.

Atelier AI provides an interactive workspace where users can ask questions, explore technical concepts, and receive AI-generated responses through a clean, premium interface.

## ✨ Features

- **AI-powered conversations:** Generate answers using Groq LLMs.
- **Modern UI:** Premium interface with warm ivory, charcoal, and muted olive styling.
- **Conversational context:** Supports follow-up questions using recent chat history.
- **Model configuration:** Configure the selected model, temperature, and maximum tokens.
- **Suggested prompts:** Quick-start questions for exploring AI and programming.
- **API integration:** Securely load the Groq API key through environment variables.
- **Chat management:** Start new conversations and clear the current chat.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| LangChain | LLM integration and prompt management |
| Groq API | AI inference |
| GPT OSS 20B | Language model |
| python-dotenv | Environment variable management |

## 🏗️ Application Architecture

```text
User
  |
  v
Streamlit User Interface
  |
  v
Chat Input & Conversation Context
  |
  v
LangChain Prompt Template
  |
  v
ChatGroq Integration
  |
  v
Groq API
  |
  v
AI Generated Response
  |
  v
Streamlit Chat Interface
```

## 📂 Project Structure

```text
q-aChatBot/
│
├── app.py
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Akvish001/q-aChatBot.git
cd q-aChatBot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🧠 How It Works

1. The user enters a question through the Streamlit chat interface.
2. The application retrieves recent conversation messages.
3. LangChain prepares the conversation prompt.
4. ChatGroq sends the request to the configured Groq model.
5. The model generates a response.
6. Streamlit displays the answer and maintains the current conversation context.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used to authenticate with Groq |

## 🚀 Future Improvements

- Persistent conversation history.
- Multiple model support.
- Export conversations.
- Document-based question answering using RAG.
- Streaming AI responses.
- Voice-based interaction.

## 👨‍💻 Author

**Aman Kumar**

GitHub: [@Akvish001](https://github.com/Akvish001)

---

*Built as part of my journey into Generative AI, LangChain, and AI application development.*

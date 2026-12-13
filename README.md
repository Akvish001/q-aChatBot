# ✦ AMAN'S AI – Intelligent Q&A Assistant

A modern AI-powered conversational assistant built using **Python, Streamlit, LangChain, and Groq**.

AMAN'S AI is a hands-on Generative AI project designed to provide an interactive space where users can ask questions, explore technical concepts, and receive AI-generated responses through a clean and professional interface.

This is one of my first practical projects in Generative AI development and an important step in my journey towards building advanced AI applications, AI agents, and Forward Deployed Engineering solutions.

---

## ✨ Features

- **AI-Powered Conversations:** Generate intelligent responses using Groq LLMs.
- **Modern User Interface:** Premium design with warm ivory, charcoal, and muted olive styling.
- **Conversational Context:** Supports follow-up questions using recent conversation history.
- **Model Configuration:** Configure the AI model, temperature, and maximum tokens.
- **Suggested Prompts:** Quick-start questions for exploring AI, Python, RAG, and Generative AI.
- **Groq API Integration:** Connect to Groq using environment variables.
- **Chat Management:** Start new conversations and clear the current chat.
- **Responsive Layout:** Interactive Streamlit-based workspace.

## 🖥️ Application Preview

The application features a modern AI workspace with:

- Premium dark sidebar navigation.
- Clean and spacious chat interface.
- Model configuration panel.
- Suggested questions for quick interaction.
- Minimal and professional visual styling.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and user interface |
| LangChain | LLM integration and prompt management |
| Groq API | AI inference |
| GPT OSS 20B | Language model |
| python-dotenv | Environment variable management |

## 🏗️ Application Architecture

```text
              USER
                |
                v
       STREAMLIT INTERFACE
                |
                v
       CHAT INPUT & HISTORY
                |
                v
       LANGCHAIN PROMPT
                |
                v
         CHATGROQ
                |
                v
            GROQ API
                |
                v
       GPT OSS 20B MODEL
                |
                v
       GENERATED RESPONSE
                |
                v
       STREAMLIT CHAT UI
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

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Akvish001/q-aChatBot.git
```

```bash
cd q-aChatBot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## ⚙️ How It Works

1. The user enters a question through the Streamlit chat interface.
2. The application retrieves recent conversation messages.
3. LangChain prepares the prompt and conversation context.
4. ChatGroq sends the request to the Groq API.
5. The configured language model generates a response.
6. Streamlit displays the response in the chat interface.
7. Recent messages are maintained to support follow-up questions.

---

## 🌱 My First Generative AI Project – Learning Journey

AMAN'S AI is one of my first hands-on projects in my journey into Generative AI and AI application development.

When I started building this project, I was still learning how Large Language Models (LLMs), APIs, LangChain, prompt templates, and Streamlit work together.

Coming from an application support background, moving into AI development was a new experience for me.

Instead of limiting myself to theoretical learning, I wanted to build a working application and understand how different components communicate with each other.

I started with a basic Question & Answer chatbot and gradually improved it by integrating Groq, implementing LangChain, maintaining conversation context, and redesigning the user interface.

This project helped me understand how an AI-powered application works, from user input to model inference and response generation.

## 🧩 Challenges I Faced

Building this project was not just about writing code. It involved debugging, experimenting, understanding new concepts, and solving practical issues.

### 1. Understanding LLM Integration

Initially, understanding how an application communicates with an LLM through an API was challenging.

I learned how to configure API credentials, select models, send prompts, and process model responses.

### 2. Learning LangChain

Understanding LangChain components such as Chat Models, Prompt Templates, Output Parsers, and chains took time.

I learned how to connect these components to create a complete response-generation workflow.

### 3. API and Model Compatibility

I encountered model availability and compatibility issues while experimenting with different LLM providers.

I learned that model identifiers, API configurations, and provider integrations must be correctly matched.

### 4. Python Dependencies and Environment Setup

Installing packages and resolving Python environment issues was another challenge.

I encountered package installation errors and learned to use Python's module-based pip installation and verify dependencies.

### 5. Improving the User Interface

The initial chatbot interface was very basic.

I wanted to make it look more like a professional AI product, so I experimented with Streamlit layouts, custom CSS, typography, sidebar navigation, chat components, and a refined color palette.

### 6. Maintaining Conversation Context

I wanted the chatbot to understand follow-up questions instead of treating every question independently.

I learned how to maintain recent conversation history and include previous messages in subsequent prompts.

## 📚 What I Learned

Through this project, I gained practical experience in:

- Python-based AI application development.
- Generative AI and Large Language Models.
- Groq API integration.
- LangChain fundamentals.
- Prompt engineering and prompt templates.
- LLM response parsing.
- Streamlit application development.
- Environment variable management.
- API debugging and model compatibility.
- Conversational context management.
- Building professional AI interfaces.

## 🔮 Future Improvements

This is just the beginning. I plan to extend AMAN'S AI with more advanced capabilities.

- **RAG Integration:** Enable users to ask questions from uploaded PDFs and documents.
- **Document Intelligence:** Add document processing and contextual question answering.
- **Persistent Memory:** Store conversations across application sessions.
- **Multiple LLM Providers:** Support different language models and providers.
- **Streaming Responses:** Display AI-generated responses in real time.
- **Agentic AI Capabilities:** Introduce tools and task execution so the assistant can perform actions beyond generating text.
- **Export Conversations:** Allow users to download chat conversations.

## 👨‍💻 About Me

**Aman Kumar**

Aspiring AI Engineer | Generative AI | Agentic AI | Forward Deployed Engineering

I am actively learning and building practical AI applications while transitioning towards AI Engineering and Forward Deployed Engineering.

I enjoy learning through hands-on projects, solving technical challenges, and turning AI concepts into working applications.

**GitHub:** https://github.com/Akvish001

**Project Repository:** https://github.com/Akvish001/q-aChatBot

---

*Built with curiosity, continuous learning, and hands-on experimentation.* ✦

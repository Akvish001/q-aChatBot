
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Aman's Q&A Chatbot | Intelligent Workspace",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --ivory: #F3F0E9;
    --paper: #FAF9F6;
    --charcoal: #252A25;
    --olive: #858B70;
    --gold: #B5A477;
    --muted: #85847C;
    --border: #E5E0D6;
}

.stApp {
    background: var(--ivory);
    color: var(--charcoal);
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: var(--ivory);
}

[data-testid="stSidebar"] {
    background: var(--charcoal);
    border-right: 1px solid #41453E;
}

[data-testid="stSidebar"] > div:first-child {
    background: var(--charcoal);
    padding: 1.5rem 1rem;
}

[data-testid="stSidebar"] * {
    color: #EAE8DF;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 8px;
}

.brand-icon {
    width: 43px;
    height: 43px;
    background: var(--gold);
    color: var(--charcoal);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
}

.brand-name {
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 1.4px;
    color: #F4F0E7;
}

.brand-sub {
    color: #A9AA9F;
    font-size: 9px;
    letter-spacing: 2px;
}

.sidebar-label {
    color: #A8AA9D;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.8px;
    margin: 25px 0 10px;
}

.main-heading {
    font-family: 'Playfair Display', serif;
    font-size: clamp(35px, 5vw, 55px);
    font-weight: 700;
    color: #292D27;
    letter-spacing: -1.5px;
    line-height: 1.2;
}

.main-subtitle {
    color: #88867D;
    font-size: 15px;
    margin-top: 8px;
    margin-bottom: 35px;
}

.eyebrow {
    color: #888B73;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.welcome-card {
    background: var(--paper);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 25px;
    margin: 15px 0;
}

.welcome-card h3 {
    color: #30342D;
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    margin-bottom: 8px;
}

.welcome-card p {
    color: #89877E;
    font-size: 13px;
}

div.stButton > button {
    background: #30372F;
    color: #F8F6EF;
    border: 1px solid #30372F;
    border-radius: 9px;
    padding: 10px 16px;
    font-weight: 600;
    transition: all .2s ease;
}

div.stButton > button:hover {
    background: #858B70;
    border-color: #858B70;
    color: white;
}

[data-testid="stChatMessage"] {
    background: var(--paper);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    background: var(--paper);
    border: 1px solid #DAD5CA;
    border-radius: 14px;
}

[data-testid="stChatInput"] textarea {
    color: #30342D;
}

.stTextInput input {
    background: #343A33;
    color: white;
    border: 1px solid #53594F;
    border-radius: 8px;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #343A33;
    border-color: #53594F;
    color: white;
    border-radius: 8px;
}

.stSlider [data-baseweb="slider"] {
    color: var(--gold);
}

hr {
    border-color: #4B5048;
}

.main hr {
    border-color: var(--border);
}

.status-pill {
    background: #394238;
    color: #C4CBB2;
    border: 1px solid #59634F;
    padding: 7px 12px;
    border-radius: 20px;
    font-size: 11px;
    display: inline-block;
}

.footer {
    color: #99968D;
    font-size: 10px;
    letter-spacing: 1.5px;
    text-align: center;
    padding: 20px 0;
}

#MainMenu, footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---------------- PROMPT ----------------
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are Atelier AI, a professional and helpful AI assistant. "
     "Give accurate, clear and structured answers. "
     "Use simple language when explaining technical concepts."),
    ("user", "{question}")
])


# ---------------- LLM FUNCTION ----------------
def generate_response(question, history, api_key, model, temperature, max_tokens):
    llm = ChatGroq(
        model=model,
        groq_api_key=api_key,
        temperature=temperature,
        max_tokens=max_tokens
    )

    messages = [
        ("system",
         "You are Aman's Q&A Chatbot, a professional and helpful AI assistant. "
         "Give accurate, clear and structured answers. "
         "Use simple language when explaining technical concepts.")
    ]

    for item in history[-10:]:
        messages.append((item["role"], item["content"]))

    messages.append(("user", question))

    chat_prompt = ChatPromptTemplate.from_messages(messages)
    chain = chat_prompt | llm | StrOutputParser()

    return chain.invoke({})


# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-icon">✦</div>
        <div>
            <div class="brand-name">Aman's AI</div>
            <div class="brand-sub">INTELLIGENT WORKSPACE</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown('<div class="sidebar-label">WORKSPACE</div>',
                unsafe_allow_html=True)

    if st.button("＋  New Conversation", use_container_width=True):
        if st.session_state.messages:
            st.session_state.chat_history.append(
                st.session_state.messages.copy()
            )
        st.session_state.messages = []
        st.rerun()

    st.markdown('<div class="sidebar-label">RECENT ACTIVITY</div>',
                unsafe_allow_html=True)

    if st.session_state.messages:
        for item in reversed(st.session_state.messages):
            if item["role"] == "user":
                st.caption("◷ " + item["content"][:28])
    else:
        st.caption("Your conversations will appear here.")

    st.markdown("---")

    st.markdown('<div class="sidebar-label">MODEL CONFIGURATION</div>',
                unsafe_allow_html=True)

    env_key = os.getenv("GROQ_API_KEY", "")

    api_key = st.text_input(
        "Groq API Key",
        value=env_key,
        type="password"
    )

    model_name = st.selectbox(
        "Select Model",
        ["openai/gpt-oss-20b"]
    )

    temperature = st.slider(
        "Temperature",
        0.0, 1.0, 0.7, 0.1
    )

    max_tokens = st.slider(
        "Maximum Tokens",
        50, 1000, 300, 50
    )

    st.markdown("---")

    st.markdown('<div class="sidebar-label">SYSTEM STATUS</div>',
                unsafe_allow_html=True)

    if api_key:
        st.markdown(
            '<span class="status-pill">● API CONFIGURED</span>',
            unsafe_allow_html=True
        )
    else:
        st.warning("API key required")

    st.caption("Powered by Groq · LangChain")

    st.markdown("---")

    if st.button("Clear Current Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ---------------- MAIN CONTENT ----------------
st.markdown(
    '<div class="eyebrow">YOUR PERSONAL AI WORKSPACE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-heading">Think beyond.</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-subtitle">'
    'An intelligent space for ideas, questions and meaningful answers.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------- WELCOME SCREEN ----------------
if not st.session_state.messages:

    st.markdown("""
    <div class="welcome-card">
        <h3>What would you like to explore today?</h3>
        <p>Ask a question, understand a concept, or discover something new.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="eyebrow">SUGGESTED PROMPTS</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("✦  Explain Generative AI", use_container_width=True):
            st.session_state.pending_question = (
                "Explain Generative AI in simple words with examples."
            )
            st.rerun()

        if st.button("⌘  Explain Python concepts", use_container_width=True):
            st.session_state.pending_question = (
                "Explain important Python concepts for beginners."
            )
            st.rerun()

    with col2:
        if st.button("◈  What is RAG?", use_container_width=True):
            st.session_state.pending_question = (
                "Explain Retrieval Augmented Generation (RAG)."
            )
            st.rerun()

        if st.button("◎  Explore AI Agents", use_container_width=True):
            st.session_state.pending_question = (
                "What are AI agents and how do they work?"
            )
            st.rerun()


# ---------------- DISPLAY CHAT ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------- CHAT INPUT ----------------
user_input = st.chat_input("Write your message here...")

if user_input:
    st.session_state.pending_question = user_input
    st.rerun()


# ---------------- GENERATE ANSWER ----------------
if "pending_question" in st.session_state:

    question = st.session_state.pending_question
    del st.session_state.pending_question

    if not api_key:
        st.error("Please enter your Groq API key in the sidebar.")

    else:
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Aman's AI is thinking..."):

                try:
                    history = [
                        {"role": m["role"], "content": m["content"]}
                        for m in st.session_state.messages[:-1]
                    ]

                    response = generate_response(
                        question,
                        history,
                        api_key,
                        model_name,
                        temperature,
                        max_tokens
                    )

                    st.markdown(response)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response
                    })

                except Exception as e:
                    st.error(f"Unable to generate response: {e}")


# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown("""
<div class="footer">
    ATELIER AI &nbsp; · &nbsp; BUILT WITH STREAMLIT, LANGCHAIN & GROQ
</div>
""", unsafe_allow_html=True)

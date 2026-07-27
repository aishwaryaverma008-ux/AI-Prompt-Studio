# 🚀 AI Prompt Studio

A modern, professional **Streamlit** web application for Prompt Engineering and AI content generation powered by **Groq API** and **OpenAI API**.

Designed with a sleek **glassmorphic blue-purple design theme**, responsive dashboard layout, token counters, response timers, and modular Python architecture.

---

## 🌟 Key Features

1. **📝 Prompt Templates Tab**:
   - 10+ dynamic prompt engineering templates:
     - *Explain Topic*, *Summarize Text*, *Translate Text*, *Email Generator*, *Story Generator*, *Blog Writer*, *Resume Improvement*, *Interview Questions*, *SQL Query Generator*, *Code Explanation*.
   - Live prompt preview before sending to LLM.
   - Dynamic user input parameters.

2. **💬 Custom AI Chat Tab**:
   - Freeform chat interface with custom system instructions/personas.
   - Stateful chat history maintained via `st.session_state`.
   - Clear chat history & export conversation as `.txt`.

3. **💻 Code Generator Tab**:
   - Synthesizes clean code solutions in **Python, Java, C, C++, and JavaScript**.
   - Syntax highlighting, complexity breakdown, and download code file option.

4. **📧 Email Writer Tab**:
   - Custom email drafting with customizable tone (*Professional, Friendly, Formal, Casual, Urgent*).

5. **📚 STEM Study Assistant Tab**:
   - Generates high-yield **Study Notes**, 5-question **MCQ Quizzes** with explanations, and **Flashcards** across Computer Science, Math, Physics, and Chemistry.

6. **⚡ Performance & Diagnostics**:
   - **Response Timer**: Tracks latency (in seconds) for every API request.
   - **Token Counter**: Estimates and displays token consumption.
   - **Robust Exception Handling**: Graceful error handling for invalid API keys, rate limits, timeouts, and connection failures.

---

## 📁 Project Architecture

```
AI_Prompt_Studio/
│
├── app.py                  # Main Streamlit dashboard application & layout
├── requirements.txt        # Python package dependencies
├── README.md               # Setup and architecture documentation
├── .env.example            # Environment variables template file
│
├── utils/
│   ├── api.py              # Reusable API wrapper for Groq & OpenAI calls
│   ├── prompts.py          # Prompt templates registry & string formatters
│   ├── helpers.py          # Sidebar controls, metrics, session state helpers
│   └── styles.py           # Custom Glassmorphism CSS theme & styling rules
│
├── assets/
│   └── logo.png            # Application logo
│
└── pages/                  # Streamlit Multi-Page Modules
    ├── Prompt_Templates.py # Tab 1 module
    ├── AI_Chat.py          # Tab 2 module
    ├── Code_Generator.py   # Tab 3 module
    ├── Email_Writer.py     # Tab 4 module
    └── Study_Assistant.py  # Tab 5 module
```

---

## 🚀 Quickstart & Installation

### Step 1: Clone or Navigate to Project Directory
```bash
cd d:/AISH
```

### Step 2: Install Dependencies
Install the required packages using `pip`:
```bash
pip install -r requirements.txt
```

### Step 3: Configure API Keys (Optional `.env` file)
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Open `.env` and add your Groq or OpenAI API key:
```env
GROQ_API_KEY=gsk_your_groq_api_key_here
OPENAI_API_KEY=sk-your_openai_api_key_here
```
*(Note: You can also enter your API key directly in the application sidebar password field).*

### Step 4: Run the Application
Launch the Streamlit dev server:
```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## 🎓 Code Concepts for Computer Science Students

1. **Modular Architecture**: Code logic is separated into UI layout (`app.py`), styling (`utils/styles.py`), API communication (`utils/api.py`), and prompt definitions (`utils/prompts.py`).
2. **Session State Management**: Uses Streamlit's `st.session_state` dictionary to persist chat history, parameter selections, and last generated responses across re-renders.
3. **Dynamic Prompt Formatting**: Uses Python string template placeholders `{topic}`, `{target_audience}` formatted dynamically based on user input dictionary.
4. **Exception Handling**: Catches specific API errors (`AuthenticationError`, `RateLimitError`, `APITimeoutError`) to prevent application crashes and display clean user alerts.

---

## 📜 License & Credits

Made with ❤️ using **Streamlit** + **Groq API** + **OpenAI API**.

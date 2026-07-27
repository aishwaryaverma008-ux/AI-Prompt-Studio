"""
app.py
------
Main application entry point for AI Prompt Studio.
Configures page layout, injects custom glassmorphism styles, renders sidebar parameters,
hero section with feature cards, 5 interactive feature tabs, and footer.

Run application with:
    streamlit run app.py
"""

import streamlit as st
from utils.styles import inject_custom_css
from utils.helpers import (
    initialize_session_state,
    render_sidebar_controls,
    render_glass_card,
    render_footer
)

# Import page modules
from pages.Prompt_Templates import render_prompt_templates_page
from pages.AI_Chat import render_ai_chat_page
from pages.Code_Generator import render_code_generator_page
from pages.Email_Writer import render_email_writer_page
from pages.Study_Assistant import render_study_assistant_page

def main():
    # 1. Page Configuration
    st.set_page_config(
        page_title="AI Prompt Studio",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # 2. Inject Custom Glassmorphism CSS & Initialize Session State
    inject_custom_css()
    initialize_session_state()

    # 3. Render Sidebar & Fetch Active Configuration Parameters
    config = render_sidebar_controls()

    # 4. Main Hero Section
    st.markdown(
        """
        <div class="hero-banner">
            <div class="hero-title">🚀 AI Prompt Studio</div>
            <div class="hero-subtitle">
                Generate high-quality AI responses using Prompt Templates powered by Groq & OpenAI APIs.
                Supercharge your workflow with custom chat, multi-language code generation, email writing, and STEM study tools.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # 5. Feature Cards Dashboard (4 Grid Cards)
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            render_glass_card(
                icon="📝",
                title="Content Generator",
                description="Generate blogs, summaries, stories, and resume polish using templates.",
                badge="10 Templates"
            ),
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            render_glass_card(
                icon="💻",
                title="Code Generator",
                description="Produce clean code with syntax highlighting in Python, Java, C++, JS, and C.",
                badge="5 Languages"
            ),
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            render_glass_card(
                icon="📧",
                title="Email Writer",
                description="Draft professional, persuasive, formal, or friendly email correspondence.",
                badge="Tone Selection"
            ),
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            render_glass_card(
                icon="📚",
                title="Study Assistant",
                description="Create comprehensive study notes, multiple-choice quizzes, and Q&A flashcards.",
                badge="STEM Focused"
            ),
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # 6. Five Interactive Feature Tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📝 Prompt Templates",
        "💬 Custom AI Chat",
        "💻 Code Generator",
        "📧 Email Writer",
        "📚 Study Assistant"
    ])

    with tab1:
        render_prompt_templates_page(config)

    with tab2:
        render_ai_chat_page(config)

    with tab3:
        render_code_generator_page(config)

    with tab4:
        render_email_writer_page(config)

    with tab5:
        render_study_assistant_page(config)

    # 7. Render Footer
    render_footer()

if __name__ == "__main__":
    main()

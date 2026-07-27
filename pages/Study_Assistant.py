"""
pages/Study_Assistant.py
------------------------
Study Assistant Module for AI Prompt Studio.
Generates comprehensive study notes, multiple-choice quizzes with explanations,
and flashcard Q&A sets across CS, Math, Physics, and Chemistry.
"""

import streamlit as st
from utils.prompts import STUDY_TEMPLATES
from utils.api import call_llm_api
from utils.helpers import render_metrics_row, initialize_session_state
from utils.styles import inject_custom_css

def render_study_assistant_page(config: dict):
    """
    Renders the Study Assistant interface.

    Args:
        config: Dictionary containing API configuration (provider, api_key, model, temperature, max_tokens)
    """
    st.markdown("## 📚 Study Assistant")
    st.markdown("Generate high-yield notes, interactive quizzes, or flashcards for STEM subjects.")

    col_sub, col_top = st.columns([1, 2])
    with col_sub:
        subject = st.selectbox(
            "Choose Subject",
            options=["Computer Science", "Math", "Physics", "Chemistry"],
            index=0,
            key="sa_subject_select"
        )
    with col_top:
        topic = st.text_input(
            "Topic / Unit Concept",
            placeholder="e.g., Graph Algorithms (Dijkstra/BFS), Integration techniques, Quantum Mechanics",
            key="sa_topic_input"
        )

    st.markdown("### 🛠️ Choose Action")
    col_a, col_b, col_c = st.columns(3)

    action_type = None
    with col_a:
        if st.button("📝 Generate Notes", type="primary", use_container_width=True, key="sa_btn_notes"):
            action_type = "notes"
    with col_b:
        if st.button("❓ Generate Quiz", type="primary", use_container_width=True, key="sa_btn_quiz"):
            action_type = "quiz"
    with col_c:
        if st.button("🎴 Generate Flashcards", type="primary", use_container_width=True, key="sa_btn_flashcards"):
            action_type = "flashcards"

    if action_type:
        if not topic.strip():
            st.warning("⚠️ Please enter a topic to generate study materials.")
        else:
            template_str = STUDY_TEMPLATES[action_type]
            prompt = template_str.format(subject=subject, topic=topic.strip())
            
            system_prompt = f"You are a distinguished university professor in {subject} and expert educator."

            with st.spinner(f"🎓 Generating {action_type} for {topic}..."):
                response = call_llm_api(
                    provider=config["provider"],
                    api_key=config["api_key"],
                    model=config["model"],
                    prompt=prompt,
                    system_prompt=system_prompt,
                    temperature=config["temperature"],
                    max_tokens=config["max_tokens"]
                )

            if response["success"]:
                st.success(f"✅ {action_type.capitalize()} generated!")
                st.session_state["sa_last_content"] = response["content"]
                st.session_state["sa_last_time"] = response["time_taken"]
                st.session_state["sa_last_tokens"] = response["tokens_used"]
                st.session_state["sa_last_type"] = action_type
            else:
                st.error(f"❌ {response['error']}")

    if "sa_last_content" in st.session_state and st.session_state["sa_last_content"]:
        st.markdown("---")
        st.markdown(f"### 📖 Study Material: {st.session_state.get('sa_last_type', '').capitalize()}")

        render_metrics_row(
            st.session_state.get("sa_last_time", 0.0),
            st.session_state.get("sa_last_tokens", 0)
        )

        st.markdown("---")

        content = st.session_state["sa_last_content"]
        st.markdown(content)

        st.markdown("---")

        st.download_button(
            label="📥 Download Study Material (.txt)",
            data=content,
            file_name=f"study_{st.session_state.get('sa_last_type', 'material')}.txt",
            mime="text/plain",
            use_container_width=True,
            key="sa_download_btn"
        )

if __name__ == "__main__":
    st.set_page_config(page_title="Study Assistant - AI Prompt Studio", page_icon="📚", layout="wide")
    inject_custom_css()
    initialize_session_state()
    from utils.helpers import render_sidebar_controls
    config = render_sidebar_controls()
    render_study_assistant_page(config)

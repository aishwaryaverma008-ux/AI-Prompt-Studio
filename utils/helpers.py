"""
utils/helpers.py
----------------
Utility functions for session management, sidebar controls, metrics,
download triggers, and reusable UI components across AI Prompt Studio.
"""

import os
import streamlit as st
from typing import Tuple, Dict, Any

def initialize_session_state():
    """Initializes Streamlit session_state keys with default values if not present."""
    defaults = {
        "provider": "Groq",
        "api_key": "",
        "model": "llama-3.3-70b-versatile",
        "temperature": 0.7,
        "max_tokens": 1024,
        "chat_history": [],
        "active_tab": 0,
        "last_generated_content": "",
        "last_generation_time": 0.0,
        "last_token_count": 0
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

def render_sidebar_controls() -> Dict[str, Any]:
    """
    Renders the sidebar navigation & configuration controls.

    Returns:
        Dictionary of current configuration parameters.
    """
    with st.sidebar:
        # App Logo & Branding
        st.markdown(
            """
            <div style="text-align: center; padding: 1rem 0 0.5rem 0;">
                <h2 style="margin:0; background: linear-gradient(135deg, #6366f1, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                    ⚡ AI Prompt Studio
                </h2>
                <p style="font-size: 0.8rem; opacity: 0.7; margin-top: 2px;">
                    Groq & OpenAI Multi-Model Studio
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.divider()

        st.markdown("### ⚙️ API Configuration")

        # 1. API Provider Selection
        provider = st.selectbox(
            "Select API Provider",
            options=["Groq", "OpenAI"],
            index=0 if st.session_state.get("provider") == "Groq" else 1,
            help="Groq is ultra-fast & free tier friendly. OpenAI offers GPT-4o models."
        )
        st.session_state["provider"] = provider

        # 2. API Key Input
        env_key = os.getenv("GROQ_API_KEY") if provider == "Groq" else os.getenv("OPENAI_API_KEY")
        key_help = f"Key loaded from .env" if env_key else f"Enter your {provider} API key"
        
        api_key = st.text_input(
            f"{provider} API Key",
            type="password",
            value=st.session_state.get("api_key", ""),
            placeholder=f"Enter {provider} key (or use .env)",
            help=key_help
        )
        st.session_state["api_key"] = api_key

        # 3. Model Selection
        groq_models = ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "gemma2-9b-it"]
        openai_models = ["gpt-4o", "gpt-4o-mini", "gpt-4-turbo"]

        available_models = groq_models if provider == "Groq" else openai_models

        # Keep valid selected model
        curr_model = st.session_state.get("model")
        default_index = available_models.index(curr_model) if curr_model in available_models else 0

        model = st.selectbox(
            "Select AI Model",
            options=available_models,
            index=default_index
        )
        st.session_state["model"] = model

        st.divider()

        st.markdown("### 🎛️ Model Parameters")

        # 4. Temperature Slider
        temperature = st.slider(
            "Temperature (Creativity)",
            min_value=0.0,
            max_value=1.0,
            value=float(st.session_state.get("temperature", 0.7)),
            step=0.05,
            help="Lower values make output deterministic; higher values increase creativity."
        )
        st.session_state["temperature"] = temperature

        # 5. Max Tokens Slider
        max_tokens = st.slider(
            "Max Response Tokens",
            min_value=100,
            max_value=4096,
            value=int(st.session_state.get("max_tokens", 1024)),
            step=64,
            help="Maximum output length in tokens."
        )
        st.session_state["max_tokens"] = max_tokens

        st.divider()
        
        # Connection status badge
        has_key = bool(api_key or env_key)
        status_color = "#10b981" if has_key else "#f59e0b"
        status_text = f"Connected ({provider})" if has_key else f"Key Required ({provider})"

        st.markdown(
            f"""
            <div style="display: flex; align-items: center; gap: 8px; font-size: 0.85rem; padding: 0.4rem 0.8rem; background: rgba(255,255,255,0.05); border-radius: 8px; border: 1px solid rgba(255,255,255,0.1);">
                <span style="height: 10px; width: 10px; background-color: {status_color}; border-radius: 50%; display: inline-block;"></span>
                <span>{status_text}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    return {
        "provider": provider,
        "api_key": api_key,
        "model": model,
        "temperature": temperature,
        "max_tokens": max_tokens
    }

def render_glass_card(icon: str, title: str, description: str, badge: str) -> str:
    """Generates HTML string for a glassmorphism dashboard feature card."""
    return f"""
    <div class="glass-card">
        <div>
            <div class="glass-card-icon">{icon}</div>
            <div class="glass-card-title">{title}</div>
            <div class="glass-card-desc">{description}</div>
        </div>
        <div class="glass-card-badge">{badge}</div>
    </div>
    """

def render_metrics_row(time_taken: float, tokens_used: int):
    """Displays execution timer and token usage metrics in styled columns."""
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            f"""
            <div class="metric-container">
                <div class="metric-value">⏱️ {time_taken:.2f}s</div>
                <div class="metric-label">Response Timer</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col2:
        st.markdown(
            f"""
            <div class="metric-container">
                <div class="metric-value">🔤 ~{tokens_used}</div>
                <div class="metric-label">Total Tokens</div>
            </div>
            """,
            unsafe_allow_html=True
        )

def render_footer():
    """Renders application footer."""
    st.markdown(
        """
        <div class="app-footer">
            Made with ❤️ using <span>Streamlit</span> + <span>Groq API</span> + <span>OpenAI API</span>
        </div>
        """,
        unsafe_allow_html=True
    )

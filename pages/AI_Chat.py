"""
pages/AI_Chat.py
----------------
Custom AI Chat Module for AI Prompt Studio.
Maintains chat history in session_state, supports custom system instructions,
renders conversation turns, and provides export/clear options.
"""

import streamlit as st
from utils.api import call_llm_api
from utils.helpers import render_metrics_row, initialize_session_state
from utils.styles import inject_custom_css

def render_ai_chat_page(config: dict):
    """
    Renders the Custom AI Chat interface.

    Args:
        config: Dictionary containing API configuration (provider, api_key, model, temperature, max_tokens)
    """
    st.markdown("## 💬 Custom AI Chat")
    st.markdown("Engage in a freeform conversational chat with your selected AI model.")

    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []

    # Optional System Instruction Expander
    with st.expander("⚙️ System Persona & Instructions", expanded=False):
        system_instruction = st.text_input(
            "System Instruction",
            value="You are a helpful, brilliant, and precise AI assistant.",
            help="Define how the AI assistant should behave, speak, or act.",
            key="chat_system_instruction"
        )

    # Chat Action Header (Clear Chat & Download Chat Log)
    col_hdr1, col_hdr2 = st.columns([3, 1])
    with col_hdr2:
        if st.button("🗑️ Clear History", type="secondary", use_container_width=True, key="chat_clear_btn"):
            st.session_state["chat_history"] = []
            st.rerun()

    # Display Existing Conversation History
    st.markdown("### 💬 Conversation")

    if not st.session_state["chat_history"]:
        st.info("👋 No conversation messages yet. Ask anything below to start chatting!")

    for msg in st.session_state["chat_history"]:
        role = msg["role"]
        content = msg["content"]
        
        if role == "user":
            with st.chat_message("user", avatar="👤"):
                st.markdown(content)
        else:
            with st.chat_message("assistant", avatar="🤖"):
                st.markdown(content)
                if "time_taken" in msg and "tokens_used" in msg:
                    st.caption(f"⏱️ {msg['time_taken']}s | 🔤 ~{msg['tokens_used']} tokens")

    st.divider()

    # Chat Input Area
    user_input = st.text_area(
        "Ask Anything",
        placeholder="Type your question or request here...",
        height=100,
        key="chat_user_input"
    )

    col_send1, col_send2 = st.columns([4, 1])
    with col_send2:
        send_btn = st.button("💬 Send", type="primary", use_container_width=True, key="chat_send_btn")

    if send_btn and user_input.strip():
        # Append User Message
        st.session_state["chat_history"].append({"role": "user", "content": user_input.strip()})

        # Build combined prompt including past context if needed
        # We pass full message context or last message
        with st.spinner("🤖 AI is thinking..."):
            response = call_llm_api(
                provider=config["provider"],
                api_key=config["api_key"],
                model=config["model"],
                prompt=user_input.strip(),
                system_prompt=system_instruction,
                temperature=config["temperature"],
                max_tokens=config["max_tokens"]
            )

        if response["success"]:
            # Append Assistant Message
            st.session_state["chat_history"].append({
                "role": "assistant",
                "content": response["content"],
                "time_taken": response["time_taken"],
                "tokens_used": response["tokens_used"]
            })
            st.rerun()
        else:
            st.error(f"❌ {response['error']}")

    # Download Chat History TXT
    if st.session_state["chat_history"]:
        st.markdown("---")
        full_chat_txt = ""
        for m in st.session_state["chat_history"]:
            prefix = "User" if m["role"] == "user" else "AI Assistant"
            full_chat_txt += f"[{prefix}]:\n{m['content']}\n\n" + "-"*40 + "\n\n"

        st.download_button(
            label="📥 Export Full Chat Log (.txt)",
            data=full_chat_txt,
            file_name="ai_chat_history.txt",
            mime="text/plain",
            key="chat_download_log_btn"
        )

if __name__ == "__main__":
    st.set_page_config(page_title="AI Chat - AI Prompt Studio", page_icon="💬", layout="wide")
    inject_custom_css()
    initialize_session_state()
    from utils.helpers import render_sidebar_controls
    config = render_sidebar_controls()
    render_ai_chat_page(config)

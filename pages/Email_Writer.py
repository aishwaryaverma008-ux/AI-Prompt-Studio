"""
pages/Email_Writer.py
---------------------
Email Writer Module for AI Prompt Studio.
Generates tailored professional, formal, casual, or friendly email drafts.
"""

import streamlit as st
from utils.api import call_llm_api
from utils.helpers import render_metrics_row, initialize_session_state
from utils.styles import inject_custom_css

def render_email_writer_page(config: dict):
    """
    Renders the Email Writer interface.

    Args:
        config: Dictionary containing API configuration (provider, api_key, model, temperature, max_tokens)
    """
    st.markdown("## 📧 Email Writer")
    st.markdown("Compose clear, polished emails tailored for any recipient and communication tone.")

    col1, col2 = st.columns(2)
    with col1:
        recipient = st.text_input(
            "Recipient",
            placeholder="e.g., Hiring Manager, Dr. Smith, Client, Team Lead",
            key="ew_recipient_input"
        )
    with col2:
        tone = st.selectbox(
            "Communication Tone",
            options=["Professional", "Friendly", "Formal", "Casual", "Urgent", "Persuasive"],
            index=0,
            key="ew_tone_select"
        )

    purpose = st.text_area(
        "Email Purpose / Key Message",
        placeholder="e.g., Requesting a meeting to discuss internship opportunities, or following up on project status.",
        height=120,
        key="ew_purpose_input"
    )

    gen_email_btn = st.button("✉️ Generate Email", type="primary", use_container_width=True, key="ew_generate_btn")

    if gen_email_btn:
        if not recipient.strip() or not purpose.strip():
            st.warning("⚠️ Please provide both a recipient and the email purpose.")
        else:
            system_prompt = "You are an expert executive assistant and master email writer."
            prompt = (
                f"Draft a clear, well-structured email with the following details:\n"
                f"- Recipient: {recipient.strip()}\n"
                f"- Tone: {tone}\n"
                f"- Main Purpose: {purpose.strip()}\n\n"
                f"Structure:\n"
                f"1. Subject Line\n"
                f"2. Salutation\n"
                f"3. Well-formatted Body\n"
                f"4. Clear Call to Action\n"
                f"5. Professional Sign-off"
            )

            with st.spinner("📧 Drafting email..."):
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
                st.success("✅ Email drafted successfully!")
                st.session_state["ew_last_email"] = response["content"]
                st.session_state["ew_last_time"] = response["time_taken"]
                st.session_state["ew_last_tokens"] = response["tokens_used"]
            else:
                st.error(f"❌ {response['error']}")

    if "ew_last_email" in st.session_state and st.session_state["ew_last_email"]:
        st.markdown("### 📨 Drafted Email Result")

        render_metrics_row(
            st.session_state.get("ew_last_time", 0.0),
            st.session_state.get("ew_last_tokens", 0)
        )

        st.markdown("---")

        email_content = st.session_state["ew_last_email"]
        st.markdown(email_content)

        st.markdown("---")

        st.download_button(
            label="📥 Download Email (.txt)",
            data=email_content,
            file_name="email_draft.txt",
            mime="text/plain",
            use_container_width=True,
            key="ew_download_btn"
        )

if __name__ == "__main__":
    st.set_page_config(page_title="Email Writer - AI Prompt Studio", page_icon="📧", layout="wide")
    inject_custom_css()
    initialize_session_state()
    from utils.helpers import render_sidebar_controls
    config = render_sidebar_controls()
    render_email_writer_page(config)

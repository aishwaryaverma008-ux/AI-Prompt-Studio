"""
pages/Code_Generator.py
-----------------------
Code Generator Module for AI Prompt Studio.
Generates production-quality code snippets with explanations in Python, Java, C, C++, JavaScript.
"""

import streamlit as st
from utils.api import call_llm_api
from utils.helpers import render_metrics_row, initialize_session_state
from utils.styles import inject_custom_css

def render_code_generator_page(config: dict):
    """
    Renders the Code Generator interface.

    Args:
        config: Dictionary containing API configuration (provider, api_key, model, temperature, max_tokens)
    """
    st.markdown("## 💻 Code Generator")
    st.markdown("Generate clean, well-commented source code for any programming problem statement.")

    # 1. Programming Language Selection
    col_lang, col_opt = st.columns([1, 1])
    with col_lang:
        language = st.selectbox(
            "Programming Language",
            options=["Python", "Java", "C", "C++", "JavaScript"],
            index=0,
            key="cg_language_select"
        )
    with col_opt:
        include_comments = st.checkbox("Include Detailed Comments", value=True, key="cg_comments_chk")

    # 2. Problem Statement Input
    problem_statement = st.text_area(
        "Problem Statement / Task Description",
        placeholder="e.g., Write a function to check if a binary tree is balanced, with O(N) time complexity.",
        height=140,
        key="cg_problem_input"
    )

    # 3. Generate Code Button
    gen_code_btn = st.button("⚡ Generate Code", type="primary", use_container_width=True, key="cg_generate_btn")

    if gen_code_btn:
        if not problem_statement.strip():
            st.warning("⚠️ Please enter a problem statement.")
        else:
            system_prompt = (
                f"You are an expert software engineer in {language}. "
                f"Generate clean, efficient, production-ready code with optimal time/space complexity. "
                f"Format code blocks using ```{language.lower()} markdown."
            )

            user_prompt = (
                f"Language: {language}\n"
                f"Include Comments: {include_comments}\n"
                f"Problem Statement:\n{problem_statement.strip()}\n\n"
                f"Provide:\n1. The complete executable code block.\n2. Brief explanation of algorithm and complexity."
            )

            with st.spinner(f"💻 Synthesizing {language} code..."):
                response = call_llm_api(
                    provider=config["provider"],
                    api_key=config["api_key"],
                    model=config["model"],
                    prompt=user_prompt,
                    system_prompt=system_prompt,
                    temperature=config["temperature"],
                    max_tokens=config["max_tokens"]
                )

            if response["success"]:
                st.success("✅ Code generated successfully!")
                st.session_state["cg_last_code"] = response["content"]
                st.session_state["cg_last_time"] = response["time_taken"]
                st.session_state["cg_last_tokens"] = response["tokens_used"]
                st.session_state["cg_last_lang"] = language
            else:
                st.error(f"❌ {response['error']}")

    # 4. Display Results
    if "cg_last_code" in st.session_state and st.session_state["cg_last_code"]:
        st.markdown("### 🛠️ Output & Code Solution")

        render_metrics_row(
            st.session_state.get("cg_last_time", 0.0),
            st.session_state.get("cg_last_tokens", 0)
        )

        st.markdown("---")

        output_content = st.session_state["cg_last_code"]
        st.markdown(output_content)

        st.markdown("---")

        # Action Buttons
        lang_ext_map = {"Python": "py", "Java": "java", "C": "c", "C++": "cpp", "JavaScript": "js"}
        ext = lang_ext_map.get(st.session_state.get("cg_last_lang", "Python"), "txt")

        st.download_button(
            label=f"📥 Download Code (. {ext})",
            data=output_content,
            file_name=f"solution.{ext}",
            mime="text/plain",
            use_container_width=True,
            key="cg_download_code_btn"
        )

if __name__ == "__main__":
    st.set_page_config(page_title="Code Generator - AI Prompt Studio", page_icon="💻", layout="wide")
    inject_custom_css()
    initialize_session_state()
    from utils.helpers import render_sidebar_controls
    config = render_sidebar_controls()
    render_code_generator_page(config)

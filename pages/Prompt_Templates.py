"""
pages/Prompt_Templates.py
--------------------------
Prompt Templates Module for AI Prompt Studio.
Allows users to select from 10 dynamic prompt templates, fill in parameter fields,
preview the substituted prompt, execute LLM generation, and copy/download results.
"""

import streamlit as st
from utils.prompts import get_all_templates, render_prompt
from utils.api import call_llm_api
from utils.helpers import render_metrics_row, initialize_session_state
from utils.styles import inject_custom_css

def render_prompt_templates_page(config: dict):
    """
    Renders the Prompt Templates page UI.

    Args:
        config: Dictionary containing API configuration (provider, api_key, model, temperature, max_tokens)
    """
    st.markdown("## 📝 Prompt Templates")
    st.markdown("Select a structured prompt template and fill in the required fields to generate optimized AI responses.")

    templates = get_all_templates()
    template_names = {t_id: t_data["name"] for t_id, t_data in templates.items()}

    # 1. Template Selector Dropdown
    selected_id = st.selectbox(
        "Choose Prompt Template Type",
        options=list(template_names.keys()),
        format_func=lambda x: f"✨ {template_names[x]} ({templates[x]['category']})",
        key="pt_template_select"
    )

    template_info = templates[selected_id]

    st.markdown(f"**Description:** _{template_info['description']}_")

    # 2. Dynamic Input Fields
    st.markdown("### 📥 Dynamic Template Inputs")
    input_values = {}

    # Create form fields dynamically based on template metadata
    fields = template_info.get("fields", [])
    
    col_left, col_right = st.columns(2)
    
    for idx, field in enumerate(fields):
        field_name = field["name"]
        field_label = field["label"]
        field_type = field.get("type", "text")
        placeholder = field.get("placeholder", "")

        # Alternate columns for nice layout
        target_col = col_left if idx % 2 == 0 else col_right

        if field_type == "text":
            input_values[field_name] = target_col.text_input(
                field_label,
                placeholder=placeholder,
                key=f"pt_input_{selected_id}_{field_name}"
            )
        elif field_type == "textarea":
            input_values[field_name] = st.text_area(
                field_label,
                placeholder=placeholder,
                height=120,
                key=f"pt_input_{selected_id}_{field_name}"
            )
        elif field_type == "select":
            options = field.get("options", [])
            input_values[field_name] = target_col.selectbox(
                field_label,
                options=options,
                key=f"pt_input_{selected_id}_{field_name}"
            )

    # 3. Live Prompt Preview
    rendered_prompt = render_prompt(selected_id, input_values)
    
    with st.expander("👁️ Preview Generated Prompt Template", expanded=False):
        st.markdown(
            f'<div class="prompt-preview-box">{rendered_prompt}</div>',
            unsafe_allow_html=True
        )

    st.divider()

    # 4. Generate Button & Execution
    generate_btn = st.button("🚀 Generate AI Response", type="primary", use_container_width=True, key="pt_generate_btn")

    if generate_btn:
        # Check empty fields
        empty_fields = [f["label"] for f in fields if not input_values.get(f["name"])]
        if empty_fields and any(f.get("type") != "select" for f in fields if f["name"] in empty_fields):
            st.warning(f"⚠️ Please fill in all required fields: {', '.join(empty_fields)}")
        else:
            with st.spinner("⚡ Processing prompt with AI model..."):
                response = call_llm_api(
                    provider=config["provider"],
                    api_key=config["api_key"],
                    model=config["model"],
                    prompt=rendered_prompt,
                    temperature=config["temperature"],
                    max_tokens=config["max_tokens"]
                )

            if response["success"]:
                st.success("✅ Response generated successfully!")
                
                # Store in session state for copy/download persistence
                st.session_state["pt_last_response"] = response["content"]
                st.session_state["pt_last_time"] = response["time_taken"]
                st.session_state["pt_last_tokens"] = response["tokens_used"]
            else:
                st.error(f"❌ {response['error']}")

    # 5. Display Response & Action Buttons
    if "pt_last_response" in st.session_state and st.session_state["pt_last_response"]:
        st.markdown("### 🎯 Generated Output")
        
        # Display Metrics (Time taken & Token count)
        render_metrics_row(
            st.session_state.get("pt_last_time", 0.0),
            st.session_state.get("pt_last_tokens", 0)
        )
        
        st.markdown("---")

        # Response Output Box
        content = st.session_state["pt_last_response"]
        st.markdown(content)

        st.markdown("---")
        
        # Action Buttons (Copy & Download TXT)
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            st.download_button(
                label="📥 Download Response (.txt)",
                data=content,
                file_name=f"prompt_output_{selected_id}.txt",
                mime="text/plain",
                use_container_width=True,
                key="pt_download_btn"
            )
        with col_btn2:
            # Copy text area preview for easy clipboard copying
            st.code(content, language="markdown")

if __name__ == "__main__":
    st.set_page_config(page_title="Prompt Templates - AI Prompt Studio", page_icon="📝", layout="wide")
    inject_custom_css()
    initialize_session_state()
    from utils.helpers import render_sidebar_controls
    config = render_sidebar_controls()
    render_prompt_templates_page(config)

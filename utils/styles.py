"""
utils/styles.py
---------------
Custom CSS styling utilities for AI Prompt Studio.
Implements a modern, glassmorphic UI with a blue-purple gradient theme.
Suitable for a 2nd-year Computer Science project with clean modular architecture.
"""

import streamlit as st

def get_custom_css() -> str:
    """
    Returns custom CSS rules for glassmorphism, blue-purple gradient hero,
    hover micro-animations, clean typography, and polished metrics.
    """
    return """
    <style>
    /* Import Modern Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;600;700&display=swap');

    /* Global Typography & Font Setup */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
    }

    /* Main Container Padding Adjustment */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    /* Gradient Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 50%, #9333ea 100%);
        border-radius: 20px;
        padding: 2.5rem 2rem;
        color: #ffffff;
        box-shadow: 0 10px 25px -5px rgba(124, 58, 237, 0.4);
        margin-bottom: 2rem;
        text-align: center;
        position: relative;
        overflow: hidden;
    }

    .hero-banner::before {
        content: "";
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.15) 0%, transparent 60%);
        pointer-events: none;
    }

    .hero-title {
        font-size: 2.75rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }

    .hero-subtitle {
        font-size: 1.15rem;
        font-weight: 400;
        opacity: 0.95;
        max-width: 700px;
        margin: 0 auto;
        line-height: 1.6;
    }

    /* Glassmorphism Feature Card Styles */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.15);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 35px 0 rgba(124, 58, 237, 0.25);
        border: 1px solid rgba(168, 85, 247, 0.4);
    }

    .glass-card-icon {
        font-size: 2.2rem;
        margin-bottom: 0.75rem;
        display: inline-block;
    }

    .glass-card-title {
        font-size: 1.2rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        color: var(--text-color, #1e293b);
    }

    .glass-card-desc {
        font-size: 0.9rem;
        opacity: 0.8;
        line-height: 1.5;
        margin-bottom: 1rem;
    }

    .glass-card-badge {
        display: inline-block;
        padding: 0.25rem 0.6rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        background: rgba(99, 102, 241, 0.2);
        color: #6366f1;
        border: 1px solid rgba(99, 102, 241, 0.3);
        width: fit-content;
    }

    /* Tab Styling Improvements */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        padding-bottom: 4px;
    }

    .stTabs [data-baseweb="tab"] {
        height: 48px;
        white-space: pre;
        border-radius: 10px;
        padding: 0 20px;
        font-weight: 600;
        font-size: 0.95rem;
        transition: all 0.2s ease;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
        color: white !important;
        box-shadow: 0 4px 14px rgba(99, 102, 241, 0.4);
    }

    /* Metric Containers Styling */
    .metric-container {
        background: rgba(99, 102, 241, 0.08);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 12px;
        padding: 0.75rem 1rem;
        text-align: center;
    }

    .metric-value {
        font-size: 1.25rem;
        font-weight: 700;
        color: #6366f1;
    }

    .metric-label {
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        opacity: 0.7;
    }

    /* Prompt Box Preview */
    .prompt-preview-box {
        background-color: rgba(15, 23, 42, 0.6);
        border-left: 4px solid #8b5cf6;
        border-radius: 8px;
        padding: 1rem;
        font-family: 'Courier New', Courier, monospace;
        font-size: 0.9rem;
        color: #e2e8f0;
        white-space: pre-wrap;
        margin-top: 0.5rem;
        margin-bottom: 1rem;
    }

    /* Footer Styling */
    .app-footer {
        text-align: center;
        padding: 2rem 0 1rem 0;
        margin-top: 3rem;
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        font-size: 0.9rem;
        opacity: 0.8;
    }

    .app-footer span {
        background: linear-gradient(135deg, #6366f1, #a855f7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }
    </style>
    """

def inject_custom_css():
    """
    Injects custom CSS styles into the Streamlit app session.
    Call this once near the top of the main app or page files.
    """
    st.markdown(get_custom_css(), unsafe_allow_html=True)

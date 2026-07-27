"""
utils/prompts.py
----------------
Registry of Prompt Templates and helper functions for AI Prompt Studio.
Provides dynamic parameter substitution for 10 core prompt engineering templates
and specialized templates for the Study Assistant.
"""

from typing import Dict, Any, List

# Dictionary of Prompt Templates
# Each template contains:
# - id: Unique string identifier
# - name: Display title
# - description: Brief summary of what the prompt produces
# - category: Domain grouping
# - template_string: Python format string with placeholders {variable}
# - fields: Metadata about required input fields (name, label, placeholder, type)

PROMPT_TEMPLATES: Dict[str, Dict[str, Any]] = {
    "explain_topic": {
        "id": "explain_topic",
        "name": "Explain Topic",
        "category": "Education & Learning",
        "description": "Explains complex concepts in simple terms with relatable examples.",
        "template_string": (
            "You are an expert teacher and master communicator.\n"
            "Explain the topic of '{topic}' in simple language suitable for a {audience_level}.\n"
            "Include key definitions, real-world analogies, and a practical example.\n"
            "Structure your response with clear headers and bullet points."
        ),
        "fields": [
            {"name": "topic", "label": "Topic / Concept", "placeholder": "e.g., Quantum Computing, Recursion, Inflation", "type": "text"},
            {"name": "audience_level", "label": "Audience Level", "options": ["Beginner / Child", "High School Student", "College Student", "Software Engineer"], "type": "select"}
        ]
    },
    "summarize_text": {
        "id": "summarize_text",
        "name": "Summarize Text",
        "category": "Text Analysis",
        "description": "Distills long articles or papers into key insights.",
        "template_string": (
            "Summarize the following text while retaining all essential key insights.\n"
            "Target Summary Format: {format}\n"
            "Length Preference: {length}\n\n"
            "--- SOURCE TEXT ---\n"
            "{text}\n"
            "--- END SOURCE TEXT ---"
        ),
        "fields": [
            {"name": "text", "label": "Source Text", "placeholder": "Paste the text you want to summarize here...", "type": "textarea"},
            {"name": "format", "label": "Output Format", "options": ["Bullet Points", "Executive Summary Paragraph", "Action Items List"], "type": "select"},
            {"name": "length", "label": "Summary Length", "options": ["Concise (100 words)", "Medium (250 words)", "Detailed (500 words)"], "type": "select"}
        ]
    },
    "translate_text": {
        "id": "translate_text",
        "name": "Translate Text",
        "category": "Language",
        "description": "Translates text between languages while preserving context and tone.",
        "template_string": (
            "Translate the following text accurately into {target_language}.\n"
            "Maintain a {tone} tone and adapt idioms appropriately for native speakers.\n\n"
            "Text to translate:\n\"\"\"\n{text}\n\"\"\""
        ),
        "fields": [
            {"name": "text", "label": "Original Text", "placeholder": "Enter text to translate...", "type": "textarea"},
            {"name": "target_language", "label": "Target Language", "placeholder": "e.g., Spanish, French, German, Japanese, Hindi", "type": "text"},
            {"name": "tone", "label": "Tone", "options": ["Natural & Fluent", "Formal / Business", "Casual / Conversational", "Literary"], "type": "select"}
        ]
    },
    "email_generator": {
        "id": "email_generator",
        "name": "Email Writing",
        "category": "Communication",
        "description": "Drafts professional, persuasive, or polite emails.",
        "template_string": (
            "Draft a professional email with the following details:\n"
            "- Recipient: {recipient}\n"
            "- Purpose / Core Message: {purpose}\n"
            "- Tone: {tone}\n\n"
            "Provide a suitable Subject Line, Salutation, Body, Call to Action, and Sign-off."
        ),
        "fields": [
            {"name": "recipient", "label": "Recipient", "placeholder": "e.g., Hiring Manager, Professor, Client, Team Lead", "type": "text"},
            {"name": "purpose", "label": "Purpose of Email", "placeholder": "e.g., Requesting a meeting, Project status update, Leave request", "type": "textarea"},
            {"name": "tone", "label": "Tone", "options": ["Professional", "Friendly", "Formal", "Casual", "Urgent"], "type": "select"}
        ]
    },
    "story_generator": {
        "id": "story_generator",
        "name": "Story Generator",
        "category": "Creative Writing",
        "description": "Generates imaginative short stories based on your prompt inputs.",
        "template_string": (
            "Write a creative short story with the following elements:\n"
            "- Genre: {genre}\n"
            "- Main Character: {protagonist}\n"
            "- Setting / World: {setting}\n"
            "- Plot Hook: {plot_hook}\n\n"
            "Focus on vivid imagery, dialogue, and compelling narrative arc."
        ),
        "fields": [
            {"name": "genre", "label": "Genre", "options": ["Sci-Fi", "Fantasy", "Mystery", "Cyberpunk", "Adventure", "Thriller"], "type": "select"},
            {"name": "protagonist", "label": "Main Character", "placeholder": "e.g., Elena - a rogue hacker with a mechanical arm", "type": "text"},
            {"name": "setting", "label": "Setting", "placeholder": "e.g., Neo-Tokyo, 2188", "type": "text"},
            {"name": "plot_hook", "label": "Plot Hook / Key Conflict", "placeholder": "e.g., Discovering an encrypted AI pulse from deep space", "type": "textarea"}
        ]
    },
    "blog_writer": {
        "id": "blog_writer",
        "name": "Blog Writer",
        "category": "Content Creation",
        "description": "Creates SEO-optimized blog posts with clear headings and structure.",
        "template_string": (
            "Write a compelling, well-researched blog post on the topic: '{topic}'.\n"
            "- Target Audience: {target_audience}\n"
            "- Primary Takeaways: {key_points}\n"
            "- Desired Length: {word_count} words\n\n"
            "Include an engaging Catchy Title, Introduction with a hook, Subheadings (H2, H3), and a Conclusion with FAQ section."
        ),
        "fields": [
            {"name": "topic", "label": "Blog Topic", "placeholder": "e.g., The Future of Autonomous AI Agents", "type": "text"},
            {"name": "target_audience", "label": "Target Audience", "placeholder": "e.g., Tech enthusiasts, Small business owners", "type": "text"},
            {"name": "key_points", "label": "Key Points / Takeaways", "placeholder": "e.g., AI productivity gains, safety concerns, ethical considerations", "type": "textarea"},
            {"name": "word_count", "label": "Approx. Word Count", "options": ["500", "800", "1200"], "type": "select"}
        ]
    },
    "resume_improvement": {
        "id": "resume_improvement",
        "name": "Resume Improvement",
        "category": "Career",
        "description": "Enhances resume bullet points using action verbs and measurable impacts.",
        "template_string": (
            "You are an expert tech recruiter and resume strategist.\n"
            "Improve the following resume content for a target role of '{job_role}'.\n\n"
            "--- ORIGINAL RESUME TEXT ---\n"
            "{resume_text}\n"
            "--- END TEXT ---\n\n"
            "Provide:\n"
            "1. Enhanced bullet points starting with strong action verbs and metric placeholders.\n"
            "2. Key skills to highlight.\n"
            "3. Specific feedback for improvement."
        ),
        "fields": [
            {"name": "job_role", "label": "Target Job Role", "placeholder": "e.g., Full Stack Engineer, Data Scientist", "type": "text"},
            {"name": "resume_text", "label": "Existing Resume Content", "placeholder": "Paste your work experience or bullet points here...", "type": "textarea"}
        ]
    },
    "interview_questions": {
        "id": "interview_questions",
        "name": "Interview Questions",
        "category": "Career & Learning",
        "description": "Generates realistic interview questions with sample ideal answers.",
        "template_string": (
            "Generate {num_questions} realistic interview questions for a {job_role} candidate at {experience_level} level.\n"
            "Focus Area: {focus_area}\n\n"
            "For each question, provide:\n"
            "- Question\n"
            "- Purpose / What the interviewer is testing\n"
            "- Model Answer or key points to include"
        ),
        "fields": [
            {"name": "job_role", "label": "Job Role", "placeholder": "e.g., Python Developer, DevOps Specialist", "type": "text"},
            {"name": "experience_level", "label": "Experience Level", "options": ["Entry-Level / Intern", "Mid-Level", "Senior / Lead"], "type": "select"},
            {"name": "focus_area", "label": "Focus Area", "options": ["Technical / System Design", "Coding & Algorithms", "Behavioral & Leadership", "Mixed"], "type": "select"},
            {"name": "num_questions", "label": "Number of Questions", "options": ["3", "5", "10"], "type": "select"}
        ]
    },
    "sql_generator": {
        "id": "sql_generator",
        "name": "SQL Query Generator",
        "category": "Development",
        "description": "Translates plain English descriptions into optimized SQL queries.",
        "template_string": (
            "You are a database administrator and SQL expert.\n"
            "Generate an optimized SQL query for {database_type}.\n\n"
            "Database Schema / Context (if any):\n{schema_context}\n\n"
            "Request Description:\n{request_desc}\n\n"
            "Provide:\n"
            "1. Clean formatted SQL query inside ```sql codeblock.\n"
            "2. Brief explanation of query logic (JOINs, aggregations, indexes used)."
        ),
        "fields": [
            {"name": "database_type", "label": "Database Engine", "options": ["PostgreSQL", "MySQL", "SQLite", "SQL Server", "Oracle"], "type": "select"},
            {"name": "schema_context", "label": "Schema Context (Optional)", "placeholder": "e.g., Table users (id, name, created_at), Table orders (id, user_id, amount)", "type": "textarea"},
            {"name": "request_desc", "label": "What query do you need?", "placeholder": "e.g., Find top 5 users with highest total order amount in 2024", "type": "textarea"}
        ]
    },
    "code_explanation": {
        "id": "code_explanation",
        "name": "Code Explanation",
        "category": "Development",
        "description": "Breaks down complex source code line-by-line or conceptually.",
        "template_string": (
            "Explain the following {language} code snippet in detail.\n"
            "Target Explanation Level: {detail_level}\n\n"
            "```\n{code_snippet}\n```\n\n"
            "Cover:\n"
            "1. High-level summary of what the code does.\n"
            "2. Key algorithm, data structures, or patterns used.\n"
            "3. Line-by-line or block-by-block breakdown.\n"
            "4. Time & Space complexity analysis (if applicable)."
        ),
        "fields": [
            {"name": "language", "label": "Programming Language", "options": ["Python", "JavaScript", "Java", "C++", "C", "Go", "Rust"], "type": "select"},
            {"name": "code_snippet", "label": "Code Snippet", "placeholder": "Paste source code snippet here...", "type": "textarea"},
            {"name": "detail_level", "label": "Detail Level", "options": ["Comprehensive Line-by-Line", "Conceptual Overview", "Complexity & Optimization Focus"], "type": "select"}
        ]
    }
}

# Study Assistant Templates
STUDY_TEMPLATES: Dict[str, str] = {
    "notes": (
        "You are an expert professor in {subject}.\n"
        "Create structured, high-yield study notes for the topic: '{topic}'.\n\n"
        "Include:\n"
        "1. Core Definitions & Principles\n"
        "2. Key Formulae / Core Concepts\n"
        "3. Real-world Examples\n"
        "4. Common Pitfalls / Exam Pitfalls\n"
        "5. Summary Cheat Sheet"
    ),
    "quiz": (
        "You are an academic examiner in {subject}.\n"
        "Create a 5-question multiple-choice quiz testing understanding of '{topic}'.\n\n"
        "For each question provide:\n"
        "- Question text\n"
        "- Options A, B, C, D\n"
        "- Correct Answer with detailed explanation"
    ),
    "flashcards": (
        "Generate 5 interactive flashcard Q&A pairs for studying '{topic}' in {subject}.\n\n"
        "Format output clearly as:\n"
        "### 🎴 Card [N]\n"
        "**Front (Question/Concept):** ...\n"
        "**Back (Answer/Explanation):** ...\n"
    )
}

def get_all_templates() -> Dict[str, Dict[str, Any]]:
    """Returns all available prompt templates."""
    return PROMPT_TEMPLATES

def get_template(template_id: str) -> Dict[str, Any]:
    """Retrieves a specific template dictionary by ID."""
    return PROMPT_TEMPLATES.get(template_id, {})

def render_prompt(template_id: str, values: Dict[str, str]) -> str:
    """
    Substitutes user input parameters into the template string.
    
    Args:
        template_id: Unique string key of the template.
        values: Dictionary containing user inputs matching field names.
        
    Returns:
        Formatted prompt string ready to send to LLM.
    """
    template_info = get_template(template_id)
    if not template_info:
        return ""
    
    template_str = template_info.get("template_string", "")
    try:
        return template_str.format(**values)
    except KeyError as e:
        # Fallback if any key is missing in format dict
        return template_str

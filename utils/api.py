"""
utils/api.py
------------
Unified API Service Layer for Groq and OpenAI integrations.
Handles client initialization, prompt execution, execution timing,
token usage estimation, and robust exception handling.
"""

import os
import time
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Load environment variables from .env file if available
load_dotenv()

def estimate_word_tokens(text: str) -> int:
    """Estimates token count based on standard word & character heuristics (~4 chars/token)."""
    if not text:
        return 0
    return max(1, len(text) // 4)

def call_llm_api(
    provider: str,
    api_key: Optional[str],
    model: str,
    prompt: str,
    system_prompt: Optional[str] = "You are AI Prompt Studio, a helpful and precise AI assistant.",
    temperature: float = 0.7,
    max_tokens: int = 1024
) -> Dict[str, Any]:
    """
    Executes a language model API call using either Groq or OpenAI SDK.

    Args:
        provider: "Groq" or "OpenAI"
        api_key: User-provided API key string (or None if relying on env vars)
        model: Selected model identifier (e.g. 'llama-3.3-70b-versatile', 'gpt-4o')
        prompt: User formatted input prompt
        system_prompt: System behavior instruction
        temperature: Creativity parameter (0.0 to 1.0)
        max_tokens: Token generation ceiling

    Returns:
        Dictionary containing:
        - success (bool)
        - content (str)
        - time_taken (float in seconds)
        - tokens_used (int)
        - error (str)
    """
    # 1. Validation: Empty Prompt
    if not prompt or not prompt.strip():
        return {
            "success": False,
            "content": "",
            "time_taken": 0.0,
            "tokens_used": 0,
            "error": "Input prompt is empty. Please enter required fields or prompt text."
        }

    # Resolve API Key (fallback to environment variables)
    effective_api_key = api_key if (api_key and api_key.strip()) else None
    if provider == "Groq" and not effective_api_key:
        effective_api_key = os.getenv("GROQ_API_KEY")
    elif provider == "OpenAI" and not effective_api_key:
        effective_api_key = os.getenv("OPENAI_API_KEY")

    # 2. Validation: Missing API Key
    if not effective_api_key:
        return {
            "success": False,
            "content": "",
            "time_taken": 0.0,
            "tokens_used": 0,
            "error": f"Missing API Key for {provider}. Please enter your key in the sidebar or set it in your .env file."
        }

    # Prepare messages payload
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    start_time = time.perf_counter()

    try:
        if provider == "Groq":
            import groq
            client = groq.Groq(api_key=effective_api_key)
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            elapsed_time = time.perf_counter() - start_time
            content = response.choices[0].message.content or ""
            
            # Extract token usage if available
            tokens_used = 0
            if hasattr(response, 'usage') and response.usage:
                tokens_used = getattr(response.usage, 'total_tokens', estimate_word_tokens(prompt + content))
            else:
                tokens_used = estimate_word_tokens(prompt + content)

            return {
                "success": True,
                "content": content,
                "time_taken": round(elapsed_time, 2),
                "tokens_used": tokens_used,
                "error": ""
            }

        elif provider == "OpenAI":
            import openai
            client = openai.OpenAI(api_key=effective_api_key)
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            elapsed_time = time.perf_counter() - start_time
            content = response.choices[0].message.content or ""

            tokens_used = 0
            if hasattr(response, 'usage') and response.usage:
                tokens_used = getattr(response.usage, 'total_tokens', estimate_word_tokens(prompt + content))
            else:
                tokens_used = estimate_word_tokens(prompt + content)

            return {
                "success": True,
                "content": content,
                "time_taken": round(elapsed_time, 2),
                "tokens_used": tokens_used,
                "error": ""
            }

        else:
            return {
                "success": False,
                "content": "",
                "time_taken": 0.0,
                "tokens_used": 0,
                "error": f"Unsupported API provider: {provider}"
            }

    # Exception Handling for Groq & OpenAI
    except Exception as e:
        elapsed_time = time.perf_counter() - start_time
        err_msg = str(e)
        
        # Categorize common errors gracefully
        if "authentication" in err_msg.lower() or "invalid api key" in err_msg.lower() or "401" in err_msg:
            friendly_err = f"Invalid API Key for {provider}. Please check your credentials."
        elif "rate limit" in err_msg.lower() or "429" in err_msg:
            friendly_err = f"Rate limit exceeded for {provider}. Please wait a moment before trying again."
        elif "timeout" in err_msg.lower():
            friendly_err = f"API request timed out. Please try again."
        elif "connection" in err_msg.lower():
            friendly_err = f"Network error connecting to {provider} servers."
        else:
            friendly_err = f"API Error: {err_msg}"

        return {
            "success": False,
            "content": "",
            "time_taken": round(elapsed_time, 2),
            "tokens_used": 0,
            "error": friendly_err
        }

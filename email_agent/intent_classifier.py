from shared.llm_client import ask_llm

def classify_intent(email_text):
    prompt = f"""
    Classify the intent of this email.

    Email:
    {email_text}

    Return JSON:
    {{
        "intent": "...",
        "confidence": 0-1
    }}
    """
    return ask_llm(prompt)
from shared.llm_client import ask_llm
import json

def summarize_text(transcript):
    prompt = f"""
    Summarize the following customer message and extract intent.

    Return ONLY JSON:
    {{
        "summary": "...",
        "intent": "...",
        "confidence": 0-1
    }}

    Transcript:
    {transcript}
    """

    response = ask_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {
            "summary": transcript[:50],
            "intent": "unknown",
            "confidence": 0
        }
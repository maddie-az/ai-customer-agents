import json
from shared.llm_client import ask_llm

def classify_intent(email_text):
    prompt = f"""
    You are an AI assistant for a financial services company.

    Classify the customer's email into one of the following intents:

    - close_account
    - update_information
    - account_access_issue
    - billing_issue
    - refund_request
    - charge_dispute
    - app_issue
    - login_problem
    - bug_report
    - fraud_report
    - suspicious_activity
    - loan_request
    - investment_inquiry
    - general_inquiry
    - other

    Also assign the correct department:
    - Account Services
    - Billing
    - Technical Support
    - Fraud / Risk
    - Financial Services
    - Customer Support

    Return ONLY valid JSON in this format:
    {{
        "intent": "...",
        "confidence": number between 0 and 1,
        "department": "...",
        "recommended_action": "..."
    }}

    Email:
    {email_text}
    """

    response = ask_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {
            "intent": "unknown", 
            "confidence": 0,
            "department": "Customer Support",
            "recommended_action": "Manual review required"
            }
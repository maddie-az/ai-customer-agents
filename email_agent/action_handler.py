def handle_action(result):
    intent = result["intent"]
    confidence = result["confidence"]
    department = result['department']


    if confidence < 0.80:
        return f"Low confidence → Route to {department} for manual review"

    if intent == "close_account":
        return "Account closure initiated (simulated)"
    elif intent == "loan_request":
        return "Loan request forwarded to Financial Services"
    elif intent in ["fraud_report", "suspicious_activity"]:
        return "Escalated to Fraud / Risk team immediately"
    elif intent in ["billing_issue", "refund_request", "charge_dispute"]:
        return "Sent to Billing department"
    elif intent in ["app_issue", "login_problem", "bug_report"]:
        return "Sent to Technical Support"
    else:
        return f"Routed to {department}"
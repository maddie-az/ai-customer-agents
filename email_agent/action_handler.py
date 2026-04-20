def handle_action(intent):
    if intent == "close_account":
        return "Account closed (simulated)"
    elif intent == "loan_request":
        return "Loan request submitted"
    else:
        return "Sent to human review"
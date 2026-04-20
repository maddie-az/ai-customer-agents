from email_agent.intent_classifier import classify_intent
from email_agent.action_handler import handle_action

email = "Hi, I want to close my account immediately."

result = classify_intent(email)
print("LLM Output:", result)

# (later you’ll parse JSON properly)
action = handle_action("close_account")
print("Action:", action)
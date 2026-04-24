from email_agent.intent_classifier import classify_intent
from email_agent.action_handler import handle_action

from voice_agent.transcriber import transcribe_audio
from voice_agent.summarizer import summarize_text

from rag_agent.query_engine import ask_question

#++++++++++++EMAIL AGENT TEST++++++++++
print("  EMAIL AGENT   ")
emails = [
    "I want to close my account",
    "I was charged twice this month",
    "There is a suspicious transaction on my account",
    "Your app crashes when I log in",
    "I want to apply for a loan"
]

for email in emails:
    print("\n==============================")
    print("Email:", email)

    result = classify_intent(email)
    action = handle_action(result)

    print("Result:", result)
    print("Action:", action)
    print("Confidence:", result["confidence"])

#+++++++++++++++VOICE AGENT TEST+++++++++
print("    VOICE AGENT     ")
audio_file = "data/sample_audio.wav"

transcript = transcribe_audio(audio_file)
print("\nTranscript:", transcript)

summary_result = summarize_text(transcript)
print("\nSummary Result:", summary_result)

action = handle_action({
    "intent": summary_result["intent"],
    "confidence": summary_result["confidence"],
    "department": "Customer Support"  # temporary
})

print("\nAction:", action)

#+++++++++++++++RAG AGENT TEST+++++++++
print("    RAG AGENT     ")
question = "What are the requirements to close an account?"

answer = ask_question(question)

print("\nQuestion:", question)
print("Answer:", answer)
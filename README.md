# 🤖 AI Multi-Agent Customer Intelligence System

A modular AI system that processes customer interactions across **email, voice, and knowledge-based queries**, using LLMs and retrieval-augmented generation (RAG) to simulate real-world enterprise automation.

---

## 📌 Overview

This project demonstrates a **multi-agent AI architecture** designed for customer operations in financial or enterprise environments.

It includes three independent but coordinated agents:

1. 📧 **Email Action Agent** — detects intent and triggers actions
2. 📚 **Regulation Q&A Agent (RAG)** — answers policy/regulation questions using documents
3. 🎤 **Voice Summarization Agent** — converts speech into structured summaries

---

## 🧠 Architecture

```text id="arch1"
                ┌──────────────────────┐
                │   Email Agent        │
                │ Intent → Action      │
                └─────────┬────────────┘
                          ↓
                 Simulated Backend Actions

User Input
     │
     ├──────────────┐
     │              │
     ↓              ↓
┌──────────┐   ┌──────────────┐
│ Voice    │   │ RAG Agent     │
│ Agent    │   │ (Docs Q&A)    │
└──────────┘   └──────────────┘
     ↓              ↓
 Summary        Regulation Answers
```

---

## ⚙️ Features

### 📧 Email Agent

* Parses customer emails
* Detects intent using LLMs
* Executes simulated business actions

  * Account closure
  * Loan request
  * Support routing

---

### 📚 RAG Agent (Regulation Q&A)

* Uses document-based retrieval
* Answers compliance/regulatory questions
* Built with vector search over policy documents

---

### 🎤 Voice Agent

* Converts audio → text (speech-to-text)
* Generates structured summaries
* Extracts intent from spoken requests

---

## 🛠️ Tech Stack

* Python
* OpenAI API (LLMs + Whisper)
* Simple rule-based orchestration
* RAG framework (LlamaIndex-style approach)
* Streamlit (optional UI)

---

## 📂 Project Structure

```text id="struct1"
email_agent/
  parser.py
  intent_classifier.py
  action_handler.py

rag_agent/
  index_builder.py
  query_engine.py
  documents/

voice_agent/
  transcriber.py
  summarizer.py

shared/
  llm_client.py
  utils.py

data/
logs/
app.py
requirements.txt
.env.example
```

---

## 🚀 How to Run

### 1. Install dependencies

```bash id="run1"
pip install -r requirements.txt
```

### 2. Set environment variables

Create `.env` file:

```text id="run2"
OPENAI_API_KEY=your_api_key_here
```

### 3. Run the system

```bash id="run3"
python app.py
```

---

## 🧪 Example Outputs

### 📧 Email Input

> "Please close my account immediately."

```json id="ex1"
{
  "intent": "close_account",
  "confidence": 0.94,
  "action": "Account closed (simulated)"
}
```

---

### 🎤 Voice Input

> "I want to close my account because I’m moving abroad."

```json id="ex2"
{
  "summary": "Customer requests account closure due to relocation.",
  "intent": "close_account"
}
```

---

### 📚 RAG Query

> "What are the requirements to close an account?"

→ Answer retrieved from regulatory documents

---

## 🧠 Design Principles

* Separation of concerns (each agent has one responsibility)
* LLM used for reasoning, not execution
* Safe simulation of real-world actions
* RAG used for grounded responses
* Modular architecture for scalability

---

## 📈 Future Improvements

* Real email integration (Gmail API)
* Live voice streaming
* Persistent vector database
* Dashboard (Power BI / Streamlit)
* Authentication + audit logs

---

## 💼 Why this project matters

This project demonstrates:

* Multi-agent AI system design
* LLM-based automation
* RAG (retrieval-augmented generation)
* Real-world enterprise workflow simulation

Relevant to roles in:

* Data Science
* AI Engineering
* Financial technology systems

---

## 👤 Author

Aspiring Data & AI Engineer

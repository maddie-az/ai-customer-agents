from rag_agent.index_builder import build_index

index = build_index()
query_engine = index.as_query_engine()

def ask_question(question):
    response = query_engine.query(question)
    return str(response)
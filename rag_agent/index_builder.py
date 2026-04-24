from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

def build_index():
    documents = SimpleDirectoryReader("rag_agent/documents").load_data()
    index = VectorStoreIndex.from_documents(documents)
    return index
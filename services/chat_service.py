from core.rag_engine import get_rag_response as core_get_rag_response

def get_chat_response(query):
    return core_get_rag_response(query)

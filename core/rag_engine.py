from .pinecone_client import init_pinecone, retrieve_vectors
from .gemini_client import generate_response
from .utils import generate_embedding

def get_rag_response(query):
    index = init_pinecone()
    print(query)
    query_embedding = generate_embedding(query)
    context = retrieve_vectors(index, query_embedding)
    return generate_response(query, context)

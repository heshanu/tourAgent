from pinecone import Pinecone
from config import Config

pc = Pinecone(api_key=Config.PINECONE_API_KEY)

# Delete the existing index (if it exists)
indexes = pc.list_indexes()
if Config.PINECONE_INDEX_NAME in [index.name for index in indexes]:
    pc.delete_index(Config.PINECONE_INDEX_NAME)

# Create a new index with dimension 384
pc.create_index(
    name=Config.PINECONE_INDEX_NAME,
    dimension=384,
    metric="cosine",
    spec={"serverless": {"cloud": "aws", "region": "us-east-1"}}  # Required for Pinecone v8.0.0+
)

def init_pinecone():
    return pc.Index(Config.PINECONE_INDEX_NAME)

def upsert_vectors(index, vectors):
    try:
        response = index.upsert(vectors=vectors)
        return response
    except Exception as e:
        print(f"Error upserting vectors: {e}")
        raise

def retrieve_vectors(index, query_embedding, top_k=5):
    # Query the index
    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True
    )

    # Correct way to extract metadata
    return [match.metadata["text"] for match in results.matches if match.metadata and "text" in match.metadata]


def get_index_stats(index_name):
    index = pc.Index(index_name)
    stats = index.describe_index_stats()
    return stats

# Get and print index statistics
stats = get_index_stats(Config.PINECONE_INDEX_NAME)
print(f"Total vectors: {stats['total_vector_count']}")
print(f"Dimension: {stats['dimension']}")
print(f"Index fullness: {stats['index_fullness']}")
print(f"Namespaces: {stats['namespaces']}")
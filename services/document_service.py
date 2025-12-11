from core.utils import extract_text_from_pdf, chunk_text, generate_embedding
from core.pinecone_client import init_pinecone, upsert_vectors

def process_pdf(filepath):
    text = extract_text_from_pdf(filepath)
    if not text:
        print("No text extracted from PDF.")
        return

    chunks = chunk_text(text)
    if not chunks:
        print("No chunks generated from text.")
        return

    vectors = [
        {
            "id": f"chunk_{i}",
            "values": generate_embedding(chunk),
            "metadata": {"text": chunk}
        }
        for i, chunk in enumerate(chunks)
    ]

    index = init_pinecone()
    upsert_vectors(index, vectors)
    print(f"Upserted {len(vectors)} vectors to Pinecone.")

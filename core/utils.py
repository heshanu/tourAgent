from sentence_transformers import SentenceTransformer
import PyPDF2

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")  # 384-dimensional

def generate_embedding(text):
    return model.encode(text).tolist()

def extract_text_from_pdf(filepath):
    text = ""
    with open(filepath, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    return text

def chunk_text(text, chunk_size=1000):
    return [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]

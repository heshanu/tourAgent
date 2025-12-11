import os

class Config:
    PINECONE_API_KEY = os.getenv("PINECONE_API_KEY","pcsk_6Hbgyw_7PzKtRM7J5oDFan9HddWTuv1SibpM6Kve9BnEqdkmu1SQUshCfZAxxDbPnVFpao")
    PINECONE_ENVIRONMENT = os.getenv("PINECONE_ENVIRONMENT","us-east-1")
    PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME","semester6")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY","AIzaSyAskBoqgX6c1PUdUrc2u7cfElAIL8CNQAM")
    UPLOAD_FOLDER = "uploads"
    HUGGINGFACE_API_KEY =os.getenv("HUGGINGFACE_API_KEY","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")

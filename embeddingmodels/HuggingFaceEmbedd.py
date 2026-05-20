from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

texts = [
    "This is Akash",
    "I love the way I learn",
    "Everyone is beautifull"
]

vector = embeddings.aembed_documents(texts)

print(vector)
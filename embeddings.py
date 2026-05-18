from langchain_huggingface import HuggingFaceEmbeddings
# The HuggingFaceEmbeddings class is a utility for generating embeddings


def get_embeddings():
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
from langchain_community.vectorstores import FAISS
# The create_vectorstore function takes in text chunks and embeddings


def create_vectorstore(chunks, embeddings):
    return FAISS.from_texts(chunks, embeddings)
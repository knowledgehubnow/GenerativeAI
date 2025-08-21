# rag_app/vector_store.py
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from django.conf import settings

def build_vector_store(file_path="/home/manish/Downloads/Manish-Kushwaha-Updated.pdf"):
    loader = PyPDFLoader(file_path)
    docs = loader.load()
    
    embeddings = OpenAIEmbeddings(api_key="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")
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local("faiss_index")
    return vectorstore

if __name__ == "__main__":
    build_vector_store()
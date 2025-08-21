# rag_app/rag_pipeline.py
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

def get_rag_answer(user_query):
    # Load stored FAISS index
    vectorstore = FAISS.load_local("faiss_index", embeddings=None, allow_dangerous_deserialization=True)

    # Search relevant context
    docs = vectorstore.similarity_search(user_query, k=3)
    context = "\n".join([d.page_content for d in docs])

    # Prompt for LLM
    template = """
    You are a helpful assistant.
    Use the context below to answer the question.
    
    Context:
    {context}
    
    Question:
    {question}
    
    Answer:
    """
    prompt = PromptTemplate(template=template, input_variables=["context", "question"])
    llm = ChatOpenAI(model="gpt-4o-mini")  # or gpt-4-turbo, gpt-3.5, etc.

    return llm.invoke(prompt.format(context=context, question=user_query)).content
